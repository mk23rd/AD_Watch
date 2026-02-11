"""DRF serializers for audit models."""

from rest_framework import serializers

from .models import AuditChange, SnapshotDiff


class AuditChangeSerializer(serializers.ModelSerializer):
    class Meta:
        model = AuditChange
        fields = ["id", "object_type", "object_key", "change_type", "details_json"]


class SnapshotDiffSerializer(serializers.ModelSerializer):
    changes = AuditChangeSerializer(many=True, read_only=True)

    class Meta:
        model = SnapshotDiff
        fields = ["id", "snapshot_from", "snapshot_to", "status", "created_at", "changes"]
