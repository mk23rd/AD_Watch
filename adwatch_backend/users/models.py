"""Models for Active Directory users."""

from django.db import models

from collectors.models import Snapshot


class ADUser(models.Model):
    """User objects captured in a snapshot."""
    snapshot = models.ForeignKey(Snapshot, on_delete=models.CASCADE)
    sid = models.CharField(max_length=255, db_index=True)
    dn = models.TextField()
    sam_account_name = models.CharField(max_length=255, db_index=True)
    display_name = models.CharField(max_length=255, blank=True, null=True)
    enabled = models.BooleanField(default=True)
    upn = models.CharField(max_length=255, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    last_logon = models.DateTimeField(blank=True, null=True)
    pwd_last_set = models.DateTimeField(blank=True, null=True)
    password_never_expires = models.BooleanField(default=False)
    locked_out = models.BooleanField(default=False)

    class Meta:
        indexes = [
            models.Index(fields=["snapshot", "sam_account_name"]),
            models.Index(fields=["snapshot", "enabled"]),
        ]

    def __str__(self) -> str:
        return self.sam_account_name
