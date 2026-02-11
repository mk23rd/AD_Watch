"""DRF serializers for AD computers."""

from rest_framework import serializers

from .models import ADComputer


class ADComputerSerializer(serializers.ModelSerializer):
    class Meta:
        model = ADComputer
        fields = [
            "id",
            "snapshot",
            "dn",
            "name",
            "enabled",
            "os_name",
            "os_version",
            "last_logon",
            "ipv4",
        ]
