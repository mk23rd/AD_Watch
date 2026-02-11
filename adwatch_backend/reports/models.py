"""Models for report definitions and exports."""

from django.db import models

from collectors.models import Snapshot


class ReportDefinition(models.Model):
    """Saved report definition with optional filters."""
    TYPE_USER = "user"
    TYPE_COMPUTER = "computer"
    TYPE_GROUP = "group"
    TYPE_GPO = "gpo"

    TYPE_CHOICES = [
        (TYPE_USER, "User"),
        (TYPE_COMPUTER, "Computer"),
        (TYPE_GROUP, "Group"),
        (TYPE_GPO, "GPO"),
    ]

    name = models.CharField(max_length=255)
    object_type = models.CharField(max_length=50, choices=TYPE_CHOICES)
    query_json = models.JSONField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.name


class ReportExport(models.Model):
    """Export job for a report definition and snapshot."""
    STATUS_PENDING = "pending"
    STATUS_RUNNING = "running"
    STATUS_COMPLETED = "completed"
    STATUS_FAILED = "failed"

    STATUS_CHOICES = [
        (STATUS_PENDING, "Pending"),
        (STATUS_RUNNING, "Running"),
        (STATUS_COMPLETED, "Completed"),
        (STATUS_FAILED, "Failed"),
    ]

    definition = models.ForeignKey(ReportDefinition, on_delete=models.CASCADE)
    snapshot = models.ForeignKey(Snapshot, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING)
    file = models.FileField(upload_to="reports/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.definition.name} ({self.snapshot_id})"
