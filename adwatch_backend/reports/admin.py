"""Admin configuration for report definitions and exports."""

from django.contrib import admin

from .models import ReportDefinition, ReportExport


@admin.register(ReportDefinition)
class ReportDefinitionAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "object_type", "created_at")
    list_filter = ("object_type",)
    search_fields = ("name",)


@admin.register(ReportExport)
class ReportExportAdmin(admin.ModelAdmin):
    list_display = ("id", "definition", "snapshot", "status", "created_at")
    list_filter = ("status",)
