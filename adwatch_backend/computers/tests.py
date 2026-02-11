"""Computers app tests."""

from django.test import TestCase

from collectors.models import Snapshot
from computers.models import ADComputer


class ADComputerQueryTests(TestCase):
    def test_computer_snapshot_filter(self):
        snapshot = Snapshot.objects.create(domain_name="example.local")
        ADComputer.objects.create(snapshot=snapshot, dn="dn", name="pc1")

        self.assertEqual(ADComputer.objects.filter(snapshot=snapshot).count(), 1)
