"""Admin configuration for AD users."""

from django.contrib import admin

from .models import ADUser


@admin.register(ADUser)
class ADUserAdmin(admin.ModelAdmin):
    list_display = ("id", "sam_account_name", "enabled", "email", "snapshot")
    list_filter = ("enabled", "snapshot")
    search_fields = ("sam_account_name", "display_name", "email")
