"""Reports app tests."""

from django.test import TestCase

from collectors.models import Snapshot
from reports.models import ReportDefinition, ReportExport


class ReportExportTests(TestCase):
    def test_report_export_creation(self):
        snapshot = Snapshot.objects.create(domain_name="example.local")
        definition = ReportDefinition.objects.create(name="Users", object_type="user")
        export = ReportExport.objects.create(definition=definition, snapshot=snapshot)

        self.assertEqual(export.status, ReportExport.STATUS_PENDING)
