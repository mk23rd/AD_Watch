"""Basic audit model tests."""

from django.test import TestCase

from audit.models import SnapshotDiff
from collectors.models import Snapshot


class SnapshotDiffTests(TestCase):
    def test_diff_model_creation(self):
        snapshot_from = Snapshot.objects.create(domain_name="example.local")
        snapshot_to = Snapshot.objects.create(domain_name="example.local")
        diff = SnapshotDiff.objects.create(snapshot_from=snapshot_from, snapshot_to=snapshot_to)

        self.assertEqual(diff.status, SnapshotDiff.STATUS_PENDING)
