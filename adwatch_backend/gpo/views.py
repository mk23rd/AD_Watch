from rest_framework import viewsets

from .models import GPO
from .serializers import GPOSerializer


class GPOViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = GPOSerializer

    def get_queryset(self):
        queryset = GPO.objects.all()
        snapshot_id = self.request.query_params.get("snapshot")
        if snapshot_id:
            queryset = queryset.filter(snapshot_id=snapshot_id)
        return queryset
