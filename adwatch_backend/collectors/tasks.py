"""Celery tasks for LDAP snapshot collection."""

from celery import shared_task
from django.db import transaction
from django.utils import timezone

from collectors.services.ldap_client import LDAPClient
from collectors.services.ldap_utils import (
    compute_members_hash,
    filetime_to_datetime,
    parse_user_account_control,
    privileged_group_names,
)
from collectors.models import Snapshot
from computers.models import ADComputer
from gpo.models import GPO
from groups.models import ADGroup, GroupMember
from users.models import ADUser


@shared_task
def collect_snapshot_task(snapshot_id: int) -> None:
    # Transition snapshot state and begin collection.
    snapshot = Snapshot.objects.get(id=snapshot_id)
    snapshot.status = Snapshot.STATUS_RUNNING
    snapshot.save(update_fields=["status"])

    ldap_client = LDAPClient()

    try:
        # Pull LDAP data sets for each object type.
        users = ldap_client.fetch_users()
        computers = ldap_client.fetch_computers()
        groups = ldap_client.fetch_groups()
        gpos = ldap_client.fetch_gpos()

        with transaction.atomic():
            # Persist snapshot data in a single transaction.
            _store_users(snapshot, users)
            _store_computers(snapshot, computers)
            _store_groups(snapshot, groups)
            _store_gpos(snapshot, gpos)

        snapshot.status = Snapshot.STATUS_COMPLETED
        snapshot.taken_at = timezone.now()
        snapshot.save(update_fields=["status", "taken_at"])
    except Exception as exc:
        snapshot.status = Snapshot.STATUS_FAILED
        snapshot.notes = f"Collection failed: {exc}"
        snapshot.save(update_fields=["status", "notes"])
        raise


def _store_users(snapshot: Snapshot, users: list[dict]) -> None:
    # Convert LDAP user entries into ADUser rows.
    objs = []
    for entry in users:
        if not entry.get("objectSid") or not entry.get("distinguishedName") or not entry.get("sAMAccountName"):
            continue
        uac = parse_user_account_control(entry.get("userAccountControl"))
        objs.append(
            ADUser(
                snapshot=snapshot,
                sid=entry.get("objectSid"),
                dn=entry.get("distinguishedName"),
                sam_account_name=entry.get("sAMAccountName"),
                display_name=entry.get("displayName"),
                enabled=uac["enabled"],
                upn=entry.get("userPrincipalName"),
                email=entry.get("mail"),
                last_logon=filetime_to_datetime(entry.get("lastLogonTimestamp")),
                pwd_last_set=filetime_to_datetime(entry.get("pwdLastSet")),
                password_never_expires=uac["password_never_expires"],
                locked_out=bool(entry.get("lockoutTime")) if entry.get("lockoutTime") else False,
            )
        )

    ADUser.objects.bulk_create(objs, batch_size=1000)


def _store_computers(snapshot: Snapshot, computers: list[dict]) -> None:
    # Convert LDAP computer entries into ADComputer rows.
    objs = []
    for entry in computers:
        if not entry.get("distinguishedName") or not entry.get("name"):
            continue
        uac = parse_user_account_control(entry.get("userAccountControl"))
        objs.append(
            ADComputer(
                snapshot=snapshot,
                dn=entry.get("distinguishedName"),
                name=entry.get("name"),
                enabled=uac["enabled"],
                os_name=entry.get("operatingSystem"),
                os_version=entry.get("operatingSystemVersion"),
                last_logon=filetime_to_datetime(entry.get("lastLogonTimestamp")),
                ipv4=entry.get("ipv4"),
            )
        )

    ADComputer.objects.bulk_create(objs, batch_size=1000)


def _store_groups(snapshot: Snapshot, groups: list[dict]) -> None:
    # Store groups first, then their members.
    group_objs = []
    member_objs = []
    privileged_names = privileged_group_names()

    for entry in groups:
        if not entry.get("distinguishedName") or not entry.get("cn"):
            continue
        members = entry.get("member", []) or []
        members_hash = compute_members_hash(members)
        name = entry.get("cn")
        group = ADGroup(
            snapshot=snapshot,
            dn=entry.get("distinguishedName"),
            name=name,
            description=entry.get("description"),
            is_privileged=name in privileged_names,
            members_count=len(members),
            members_hash=members_hash,
        )
        group_objs.append(group)

    ADGroup.objects.bulk_create(group_objs, batch_size=500)

    # Build a map of persisted groups for member relationships.
    group_map = {g.dn: g for g in ADGroup.objects.filter(snapshot=snapshot)}

    for entry in groups:
        if not entry.get("distinguishedName"):
            continue
        members = entry.get("member", []) or []
        group = group_map.get(entry.get("distinguishedName"))
        if not group:
            continue
        for member_dn in members:
            member_objs.append(
                GroupMember(
                    group=group,
                    member_dn=member_dn,
                    member_type="dn",
                )
            )

    GroupMember.objects.bulk_create(member_objs, batch_size=1000)


def _store_gpos(snapshot: Snapshot, gpos: list[dict]) -> None:
    # Convert LDAP GPO entries into GPO rows.
    objs = []
    for entry in gpos:
        if not entry.get("guid") or not entry.get("name"):
            continue
        objs.append(
            GPO(
                snapshot=snapshot,
                guid=entry.get("guid"),
                name=entry.get("name"),
                status=entry.get("status"),
                links_json=entry.get("links_json"),
                settings_hash=entry.get("settings_hash"),
            )
        )

    GPO.objects.bulk_create(objs, batch_size=500)
