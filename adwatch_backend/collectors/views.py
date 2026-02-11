"""API views for snapshot browsing and triggering."""

from django.utils import timezone
from rest_framework import status, viewsets
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Snapshot
from .serializers import SnapshotSerializer
from .tasks import collect_snapshot_task


class SnapshotViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Snapshot.objects.all()
    serializer_class = SnapshotSerializer


class SnapshotRunView(APIView):
    def post(self, request, *args, **kwargs):
        # Use provided domain name or default to the request host.
        domain_name = request.data.get("domain_name") or request.get_host()
        notes = request.data.get("notes", "")

        snapshot = Snapshot.objects.create(
            domain_name=domain_name,
            notes=notes,
            taken_at=timezone.now(),
            status=Snapshot.STATUS_PENDING,
        )

        # Kick off the collection in the background.
        collect_snapshot_task.delay(snapshot.id)

        return Response({"snapshot_id": snapshot.id}, status=status.HTTP_202_ACCEPTED)
