"""API views for computer queries."""

from datetime import timedelta

from django.utils import timezone
from rest_framework import viewsets

from .models import ADComputer
from .serializers import ADComputerSerializer


class ADComputerViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ADComputerSerializer

    def get_queryset(self):
        # Apply optional filters based on query params.
        queryset = ADComputer.objects.all()
        snapshot_id = self.request.query_params.get("snapshot")
        if snapshot_id:
            queryset = queryset.filter(snapshot_id=snapshot_id)

        os_name = self.request.query_params.get("os_name")
        if os_name:
            queryset = queryset.filter(os_name__icontains=os_name)

        stale_days = self.request.query_params.get("stale_days")
        if stale_days:
            cutoff = timezone.now() - timedelta(days=int(stale_days))
            queryset = queryset.filter(last_logon__lt=cutoff)

        return queryset
