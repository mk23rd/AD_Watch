"""DRF serializers for snapshots."""

from rest_framework import serializers

from .models import Snapshot


class SnapshotSerializer(serializers.ModelSerializer):
    class Meta:
        model = Snapshot
        fields = ["id", "domain_name", "taken_at", "status", "notes"]
