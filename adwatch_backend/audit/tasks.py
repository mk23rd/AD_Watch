"""Celery tasks for snapshot diffing."""

from celery import shared_task
from django.db import transaction

from .models import AuditChange, SnapshotDiff
from computers.models import ADComputer
from gpo.models import GPO
from groups.models import ADGroup
from users.models import ADUser


@shared_task
def diff_snapshots_task(snapshot_from_id: int, snapshot_to_id: int, diff_id: int | None = None) -> int:
    # Create or load the diff record, then mark it running.
    if diff_id:
        diff = SnapshotDiff.objects.get(id=diff_id)
    else:
        diff, _ = SnapshotDiff.objects.get_or_create(
            snapshot_from_id=snapshot_from_id,
            snapshot_to_id=snapshot_to_id,
        )

    diff.status = SnapshotDiff.STATUS_RUNNING
    diff.save(update_fields=["status"])

    try:
        with transaction.atomic():
            # Rebuild changes so results are idempotent for the same diff.
            diff.changes.all().delete()
            _diff_queryset(
                diff,
                "user",
                ADUser.objects.filter(snapshot_id=snapshot_from_id),
                ADUser.objects.filter(snapshot_id=snapshot_to_id),
                "sid",
                [
                    "sam_account_name",
                    "display_name",
                    "enabled",
                    "upn",
                    "email",
                    "last_logon",
                    "pwd_last_set",
                    "password_never_expires",
                    "locked_out",
                ],
            )
            _diff_queryset(
                diff,
                "computer",
                ADComputer.objects.filter(snapshot_id=snapshot_from_id),
                ADComputer.objects.filter(snapshot_id=snapshot_to_id),
                "dn",
                ["name", "enabled", "os_name", "os_version", "last_logon", "ipv4"],
            )
            _diff_queryset(
                diff,
                "group",
                ADGroup.objects.filter(snapshot_id=snapshot_from_id),
                ADGroup.objects.filter(snapshot_id=snapshot_to_id),
                "dn",
                ["name", "description", "is_privileged", "members_count", "members_hash"],
            )
            _diff_queryset(
                diff,
                "gpo",
                GPO.objects.filter(snapshot_id=snapshot_from_id),
                GPO.objects.filter(snapshot_id=snapshot_to_id),
                "guid",
                ["name", "status", "links_json", "settings_hash"],
            )

        diff.status = SnapshotDiff.STATUS_COMPLETED
        diff.save(update_fields=["status"])
    except Exception as exc:
        diff.status = SnapshotDiff.STATUS_FAILED
        diff.save(update_fields=["status"])
        raise exc

    return diff.id


def _diff_queryset(diff: SnapshotDiff, object_type: str, qs_from, qs_to, key_field: str, fields: list[str]) -> None:
    # Load minimal field data into maps keyed by the stable identifier.
    from_map = {row[key_field]: row for row in qs_from.values(key_field, *fields)}
    to_map = {row[key_field]: row for row in qs_to.values(key_field, *fields)}

    for key, before in from_map.items():
        after = to_map.get(key)
        if not after:
            AuditChange.objects.create(
                diff=diff,
                object_type=object_type,
                object_key=str(key),
                change_type=AuditChange.CHANGE_REMOVED,
                details_json={"before": before, "after": None},
            )
            continue
        # Record only fields that actually changed.
        changed_fields = [field for field in fields if before.get(field) != after.get(field)]
        if changed_fields:
            AuditChange.objects.create(
                diff=diff,
                object_type=object_type,
                object_key=str(key),
                change_type=AuditChange.CHANGE_MODIFIED,
                details_json={
                    "before": before,
                    "after": after,
                    "changed_fields": changed_fields,
                },
            )

    # Any keys only in the new snapshot are additions.
    for key, after in to_map.items():
        if key in from_map:
            continue
        AuditChange.objects.create(
            diff=diff,
            object_type=object_type,
            object_key=str(key),
            change_type=AuditChange.CHANGE_ADDED,
            details_json={"before": None, "after": after},
        )
