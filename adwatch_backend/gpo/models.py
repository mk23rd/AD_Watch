"""Models for Group Policy Objects."""

from django.db import models

from collectors.models import Snapshot


class GPO(models.Model):
    """GPO data captured in a snapshot."""
    snapshot = models.ForeignKey(Snapshot, on_delete=models.CASCADE)
    guid = models.CharField(max_length=255, db_index=True)
    name = models.CharField(max_length=255)
    status = models.CharField(max_length=50, default="unknown")
    links_json = models.JSONField(blank=True, null=True)
    settings_hash = models.CharField(max_length=64, blank=True, null=True)

    class Meta:
        indexes = [
            models.Index(fields=["snapshot", "guid"]),
        ]

    def __str__(self) -> str:
        return self.name
