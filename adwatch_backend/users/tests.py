"""Users app tests."""

from django.test import TestCase

from collectors.models import Snapshot
from users.models import ADUser


class ADUserQueryTests(TestCase):
    def test_user_filters_by_snapshot(self):
        snapshot = Snapshot.objects.create(domain_name="example.local")
        ADUser.objects.create(snapshot=snapshot, sid="S-1", dn="dn", sam_account_name="user1")

        self.assertEqual(ADUser.objects.filter(snapshot=snapshot).count(), 1)
