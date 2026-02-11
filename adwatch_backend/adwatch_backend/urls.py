"""URL routing for the ADWatch API and admin."""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from rest_framework.routers import DefaultRouter

from audit.views import SnapshotDiffView
from collectors.views import SnapshotRunView, SnapshotViewSet
from computers.views import ADComputerViewSet
from gpo.views import GPOViewSet
from groups.views import ADGroupViewSet
from reports.views import ReportDefinitionViewSet, ReportExportViewSet
from users.views import ADUserViewSet

# REST router for viewsets.
router = DefaultRouter()
router.register(r"snapshots", SnapshotViewSet, basename="snapshot")
router.register(r"users", ADUserViewSet, basename="aduser")
router.register(r"computers", ADComputerViewSet, basename="adcomputer")
router.register(r"groups", ADGroupViewSet, basename="adgroup")
router.register(r"gpos", GPOViewSet, basename="gpo")
router.register(r"reports/definitions", ReportDefinitionViewSet, basename="report-definition")
router.register(r"reports/exports", ReportExportViewSet, basename="report-export")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    path("api/collect/snapshot/run/", SnapshotRunView.as_view(), name="snapshot-run"),
    path("api/audit/diff/", SnapshotDiffView.as_view(), name="snapshot-diff"),
    path("api/", include(router.urls)),
]

if settings.DEBUG:
    # Serve uploaded media locally in development.
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
