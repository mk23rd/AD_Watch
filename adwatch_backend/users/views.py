"""API views for user queries."""

from datetime import timedelta

from django.utils import timezone
from rest_framework import viewsets

from .models import ADUser
from .serializers import ADUserSerializer


class ADUserViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ADUserSerializer

    def get_queryset(self):
        # Apply optional filters based on query params.
        queryset = ADUser.objects.all()
        snapshot_id = self.request.query_params.get("snapshot")
        if snapshot_id:
            queryset = queryset.filter(snapshot_id=snapshot_id)

        enabled = self.request.query_params.get("enabled")
        if enabled is not None:
            queryset = queryset.filter(enabled=enabled.lower() == "true")

        pne = self.request.query_params.get("password_never_expires")
        if pne is not None:
            queryset = queryset.filter(password_never_expires=pne.lower() == "true")

        stale_days = self.request.query_params.get("stale_days")
        if stale_days:
            cutoff = timezone.now() - timedelta(days=int(stale_days))
            queryset = queryset.filter(last_logon__lt=cutoff)

        return queryset
