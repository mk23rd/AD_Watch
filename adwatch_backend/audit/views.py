"""API views for snapshot diffing."""

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import SnapshotDiff
from .serializers import SnapshotDiffSerializer
from .tasks import diff_snapshots_task


class SnapshotDiffView(APIView):
    def get(self, request, *args, **kwargs):
        # Expect snapshot IDs as query params.
        snapshot_from = request.query_params.get("from")
        snapshot_to = request.query_params.get("to")
        if not snapshot_from or not snapshot_to:
            return Response(
                {"detail": "from and to query params are required"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        diff, created = SnapshotDiff.objects.get_or_create(
            snapshot_from_id=snapshot_from,
            snapshot_to_id=snapshot_to,
        )

        if diff.status == SnapshotDiff.STATUS_COMPLETED:
            serializer = SnapshotDiffSerializer(diff)
            return Response(serializer.data, status=status.HTTP_200_OK)

        if created or diff.status in {SnapshotDiff.STATUS_PENDING, SnapshotDiff.STATUS_FAILED}:
            # Kick off the background diff task when needed.
            diff_snapshots_task.delay(snapshot_from, snapshot_to, diff.id)
            return Response(
                {"diff_id": diff.id, "status": diff.status},
                status=status.HTTP_202_ACCEPTED,
            )

        return Response({"diff_id": diff.id, "status": diff.status}, status=status.HTTP_202_ACCEPTED)
