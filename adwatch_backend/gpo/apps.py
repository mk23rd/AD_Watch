"""Django app config for GPOs."""

from django.apps import AppConfig


class GpoConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "gpo"
