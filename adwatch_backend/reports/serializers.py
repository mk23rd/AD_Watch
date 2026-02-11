"""DRF serializers for reports."""

from rest_framework import serializers

from .models import ReportDefinition, ReportExport


class ReportDefinitionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReportDefinition
        fields = ["id", "name", "object_type", "query_json", "created_at"]


class ReportExportSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReportExport
        fields = ["id", "definition", "snapshot", "status", "file", "created_at"]
        read_only_fields = ["status", "file", "created_at"]
