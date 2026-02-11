"""Admin configuration for GPOs."""

from django.contrib import admin

from .models import GPO


@admin.register(GPO)
class GPOAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "guid", "status", "snapshot")
    list_filter = ("status", "snapshot")
    search_fields = ("name", "guid")
