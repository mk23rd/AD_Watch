"""Models for AD groups and their members."""

from django.db import models

from collectors.models import Snapshot


class ADGroup(models.Model):
    """Group objects captured in a snapshot."""
    snapshot = models.ForeignKey(Snapshot, on_delete=models.CASCADE)
    dn = models.TextField()
    name = models.CharField(max_length=255, db_index=True)
    description = models.TextField(blank=True, null=True)
    is_privileged = models.BooleanField(default=False)
    members_count = models.IntegerField(default=0)
    members_hash = models.CharField(max_length=64)

    class Meta:
        indexes = [
            models.Index(fields=["snapshot", "name"]),
            models.Index(fields=["snapshot", "is_privileged"]),
        ]

    def __str__(self) -> str:
        return self.name


class GroupMember(models.Model):
    """Member entries for an AD group."""
    group = models.ForeignKey(ADGroup, on_delete=models.CASCADE, related_name="members")
    member_dn = models.TextField()
    member_type = models.CharField(max_length=50, default="dn")

    class Meta:
        indexes = [
            models.Index(fields=["group", "member_dn"]),
        ]

    def __str__(self) -> str:
        return f"{self.group.name}: {self.member_dn}"
