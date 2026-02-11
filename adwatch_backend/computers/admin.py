"""Admin configuration for AD computers."""

from django.contrib import admin

from .models import ADComputer


@admin.register(ADComputer)
class ADComputerAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "enabled", "os_name", "snapshot")
    list_filter = ("enabled", "os_name", "snapshot")
    search_fields = ("name", "dn")
