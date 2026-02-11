"""Admin configuration for security placeholder model."""

from django.contrib import admin

from .models import SecurityPlaceholder


@admin.register(SecurityPlaceholder)
class SecurityPlaceholderAdmin(admin.ModelAdmin):
    list_display = ("id", "created_at")
