"""API views for group queries."""

from rest_framework import viewsets

from .models import ADGroup
from .serializers import ADGroupSerializer


class ADGroupViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ADGroupSerializer

    def get_queryset(self):
        # Optional snapshot and privilege filters.
        queryset = ADGroup.objects.all()
        snapshot_id = self.request.query_params.get("snapshot")
        if snapshot_id:
            queryset = queryset.filter(snapshot_id=snapshot_id)

        privileged = self.request.query_params.get("privileged")
        if privileged is not None:
            queryset = queryset.filter(is_privileged=privileged.lower() == "true")

        return queryset
