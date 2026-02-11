"""DRF serializers for AD users."""

from rest_framework import serializers

from .models import ADUser


class ADUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = ADUser
        fields = [
            "id",
            "snapshot",
            "sid",
            "dn",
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
