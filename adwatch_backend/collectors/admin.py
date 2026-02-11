"""Admin configuration for snapshot tracking."""

from django.contrib import admin

from .models import Snapshot


@admin.register(Snapshot)
class SnapshotAdmin(admin.ModelAdmin):
    list_display = ("id", "domain_name", "taken_at", "status")
    list_filter = ("status",)
    search_fields = ("domain_name",)
