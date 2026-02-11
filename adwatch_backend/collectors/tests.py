"""Collectors tests for LDAP client and snapshot model."""

from unittest.mock import patch

from django.test import TestCase

from collectors.models import Snapshot
from collectors.services.ldap_client import LDAPClient


class LDAPClientTests(TestCase):
    @patch("collectors.services.ldap_client.Connection")
    @patch("collectors.services.ldap_client.Server")
    def test_ldap_client_connects(self, mock_server, mock_connection):
        mock_connection.return_value.open.return_value = True
        mock_connection.return_value.bind.return_value = True

        client = LDAPClient()
        conn = client._connect()

        mock_server.assert_called()
        mock_connection.assert_called()
        self.assertTrue(conn.bind.called)


class SnapshotTests(TestCase):
    def test_snapshot_creation(self):
        snapshot = Snapshot.objects.create(domain_name="example.local")
        self.assertEqual(snapshot.domain_name, "example.local")
        self.assertEqual(snapshot.status, Snapshot.STATUS_PENDING)
