"""API views for report definitions and exports."""

from rest_framework import status, viewsets
from rest_framework.response import Response

from .models import ReportDefinition, ReportExport
from .serializers import ReportDefinitionSerializer, ReportExportSerializer
from .tasks import export_report_task


class ReportDefinitionViewSet(viewsets.ModelViewSet):
    queryset = ReportDefinition.objects.all()
    serializer_class = ReportDefinitionSerializer


class ReportExportViewSet(viewsets.ModelViewSet):
    queryset = ReportExport.objects.all()
    serializer_class = ReportExportSerializer

    def create(self, request, *args, **kwargs):
        serializer = ReportExportSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        report_export = serializer.save(status=ReportExport.STATUS_PENDING)
        # Run export in the background and return job id.
        export_report_task.delay(report_export.id)
        return Response({"export_id": report_export.id}, status=status.HTTP_202_ACCEPTED)
