"""Groups app tests."""

from django.test import TestCase

from collectors.models import Snapshot
from groups.models import ADGroup


class ADGroupQueryTests(TestCase):
    def test_group_privileged_filter(self):
        snapshot = Snapshot.objects.create(domain_name="example.local")
        ADGroup.objects.create(
            snapshot=snapshot,
            dn="dn",
            name="Domain Admins",
            is_privileged=True,
            members_count=0,
            members_hash="hash",
        )

        self.assertEqual(ADGroup.objects.filter(snapshot=snapshot, is_privileged=True).count(), 1)
