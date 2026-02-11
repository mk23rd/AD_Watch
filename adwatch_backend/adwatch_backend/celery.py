"""Celery app configuration and task discovery."""

import os

from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "adwatch_backend.settings")

app = Celery("adwatch_backend")
# Load Celery settings from Django settings and discover tasks.
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()
