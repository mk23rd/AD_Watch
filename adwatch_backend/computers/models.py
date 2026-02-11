"""Models for Active Directory computers."""

from django.db import models

from collectors.models import Snapshot


class ADComputer(models.Model):
    """Computer objects captured in a snapshot."""
    snapshot = models.ForeignKey(Snapshot, on_delete=models.CASCADE)
    dn = models.TextField()
    name = models.CharField(max_length=255, db_index=True)
    enabled = models.BooleanField(default=True)
    os_name = models.CharField(max_length=255, blank=True, null=True)
    os_version = models.CharField(max_length=255, blank=True, null=True)
    last_logon = models.DateTimeField(blank=True, null=True)
    ipv4 = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        indexes = [
            models.Index(fields=["snapshot", "name"]),
            models.Index(fields=["snapshot", "enabled"]),
        ]

    def __str__(self) -> str:
        return self.name
