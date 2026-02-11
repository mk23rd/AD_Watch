"""GPO app tests."""

from django.test import TestCase

from collectors.models import Snapshot
from gpo.models import GPO


class GPOQueryTests(TestCase):
    def test_gpo_snapshot_filter(self):
        snapshot = Snapshot.objects.create(domain_name="example.local")
        GPO.objects.create(snapshot=snapshot, guid="g1", name="GPO1")

        self.assertEqual(GPO.objects.filter(snapshot=snapshot).count(), 1)
