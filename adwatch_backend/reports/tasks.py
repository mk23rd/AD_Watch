"""Celery tasks for report exports."""

import csv
from datetime import timedelta
from io import StringIO

from celery import shared_task
from django.core.files.base import ContentFile
from django.utils import timezone

from computers.models import ADComputer
from gpo.models import GPO
from groups.models import ADGroup
from users.models import ADUser
from .models import ReportDefinition, ReportExport


@shared_task
def export_report_task(report_export_id: int) -> None:
    # Move export to running, generate CSV, and persist file.
    report_export = ReportExport.objects.select_related("definition", "snapshot").get(id=report_export_id)
    report_export.status = ReportExport.STATUS_RUNNING
    report_export.save(update_fields=["status"])

    try:
        definition = report_export.definition
        rows, headers = _build_report(definition, report_export.snapshot_id)

        buffer = StringIO()
        writer = csv.DictWriter(buffer, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)

        filename = f"{definition.object_type}_snapshot_{report_export.snapshot_id}_{timezone.now().date()}.csv"
        report_export.file.save(filename, ContentFile(buffer.getvalue()))
        report_export.status = ReportExport.STATUS_COMPLETED
        report_export.save(update_fields=["status", "file"])
    except Exception as exc:
        report_export.status = ReportExport.STATUS_FAILED
        report_export.save(update_fields=["status"])
        raise exc


def _build_report(definition: ReportDefinition, snapshot_id: int):
    # Route to the correct queryset and header set based on object type.
    filters = definition.query_json or {}

    if definition.object_type == ReportDefinition.TYPE_USER:
        qs = ADUser.objects.filter(snapshot_id=snapshot_id)
        qs = _apply_user_filters(qs, filters)
        headers = [
            "sid",
            "sam_account_name",
            "display_name",
            "enabled",
            "upn",
            "email",
            "last_logon",
            "pwd_last_set",
            "password_never_expires",
            "locked_out",
        ]
        rows = list(qs.values(*headers))
        return rows, headers

    if definition.object_type == ReportDefinition.TYPE_COMPUTER:
        qs = ADComputer.objects.filter(snapshot_id=snapshot_id)
        qs = _apply_computer_filters(qs, filters)
        headers = ["dn", "name", "enabled", "os_name", "os_version", "last_logon", "ipv4"]
        rows = list(qs.values(*headers))
        return rows, headers

    if definition.object_type == ReportDefinition.TYPE_GROUP:
        qs = ADGroup.objects.filter(snapshot_id=snapshot_id)
        qs = _apply_group_filters(qs, filters)
        headers = ["dn", "name", "description", "is_privileged", "members_count", "members_hash"]
        rows = list(qs.values(*headers))
        return rows, headers

    if definition.object_type == ReportDefinition.TYPE_GPO:
        qs = GPO.objects.filter(snapshot_id=snapshot_id)
        headers = ["guid", "name", "status", "links_json", "settings_hash"]
        rows = list(qs.values(*headers))
        return rows, headers

    return [], []


def _apply_user_filters(qs, filters: dict):
    # Normalize filter values that may arrive as strings.
    enabled = filters.get("enabled")
    if enabled is not None:
        if isinstance(enabled, str):
            enabled = enabled.lower() == "true"
        qs = qs.filter(enabled=bool(enabled))
    stale_days = filters.get("stale_days")
    if stale_days:
        cutoff = timezone.now() - timedelta(days=int(stale_days))
        qs = qs.filter(last_logon__lt=cutoff)
    pne = filters.get("password_never_expires")
    if pne is not None:
        if isinstance(pne, str):
            pne = pne.lower() == "true"
        qs = qs.filter(password_never_expires=bool(pne))
    return qs


def _apply_computer_filters(qs, filters: dict):
    # Apply any optional computer filters.
    os_name = filters.get("os_name")
    if os_name:
        qs = qs.filter(os_name__icontains=os_name)
    stale_days = filters.get("stale_days")
    if stale_days:
        cutoff = timezone.now() - timedelta(days=int(stale_days))
        qs = qs.filter(last_logon__lt=cutoff)
    return qs


def _apply_group_filters(qs, filters: dict):
    # Filter privileged groups when requested.
    privileged = filters.get("privileged")
    if privileged is not None:
        if isinstance(privileged, str):
            privileged = privileged.lower() == "true"
        qs = qs.filter(is_privileged=bool(privileged))
    return qs
