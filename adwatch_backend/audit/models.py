"""Models for snapshot diffs and per-object changes."""

from django.db import models

from collectors.models import Snapshot


class SnapshotDiff(models.Model):
    """Tracks the diff between two snapshots."""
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

    snapshot_from = models.ForeignKey(Snapshot, on_delete=models.CASCADE, related_name="diffs_from")
    snapshot_to = models.ForeignKey(Snapshot, on_delete=models.CASCADE, related_name="diffs_to")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("snapshot_from", "snapshot_to")

    def __str__(self) -> str:
        return f"Diff {self.snapshot_from_id} -> {self.snapshot_to_id}"


class AuditChange(models.Model):
    """Represents an object-level change inside a diff."""
    CHANGE_ADDED = "added"
    CHANGE_REMOVED = "removed"
    CHANGE_MODIFIED = "modified"

    CHANGE_CHOICES = [
        (CHANGE_ADDED, "Added"),
        (CHANGE_REMOVED, "Removed"),
        (CHANGE_MODIFIED, "Modified"),
    ]

    diff = models.ForeignKey(SnapshotDiff, on_delete=models.CASCADE, related_name="changes")
    object_type = models.CharField(max_length=50)
    object_key = models.CharField(max_length=255)
    change_type = models.CharField(max_length=20, choices=CHANGE_CHOICES)
    details_json = models.JSONField()

    class Meta:
        indexes = [
            models.Index(fields=["diff", "object_type"]),
        ]

    def __str__(self) -> str:
        return f"{self.object_type} {self.object_key} {self.change_type}"
