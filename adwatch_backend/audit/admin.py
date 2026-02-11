"""Admin configuration for audit models."""

from django.contrib import admin

from .models import AuditChange, SnapshotDiff


class AuditChangeInline(admin.TabularInline):
    """Inline changes on the diff admin page."""
    model = AuditChange
    extra = 0


@admin.register(SnapshotDiff)
class SnapshotDiffAdmin(admin.ModelAdmin):
    list_display = ("id", "snapshot_from", "snapshot_to", "status", "created_at")
    list_filter = ("status",)
    inlines = [AuditChangeInline]


@admin.register(AuditChange)
class AuditChangeAdmin(admin.ModelAdmin):
    list_display = ("id", "object_type", "object_key", "change_type", "diff")
    list_filter = ("object_type", "change_type")
    search_fields = ("object_key",)
