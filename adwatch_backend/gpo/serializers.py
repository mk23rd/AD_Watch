"""DRF serializers for GPOs."""

from rest_framework import serializers

from .models import GPO


class GPOSerializer(serializers.ModelSerializer):
    class Meta:
        model = GPO
        fields = [
            "id",
            "snapshot",
            "guid",
            "name",
            "status",
            "links_json",
            "settings_hash",
        ]
