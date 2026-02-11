"""LDAP client wrapper for paged queries."""

from __future__ import annotations

from typing import Iterable

from django.conf import settings
from ldap3 import ALL, Connection, Server, SUBTREE


class LDAPClient:
    def __init__(self) -> None:
        # Server definition is reused for all connections.
        self.server = Server(
            settings.LDAP_SERVER_URI,
            use_ssl=settings.LDAP_USE_SSL,
            connect_timeout=settings.LDAP_CONNECT_TIMEOUT,
            get_info=ALL,
        )

    def _connect(self) -> Connection:
        # Establish and bind a connection, optionally upgrading to TLS.
        conn = Connection(
            self.server,
            user=settings.LDAP_BIND_DN,
            password=settings.LDAP_BIND_PASSWORD,
            auto_bind=False,
        )
        conn.open()
        if settings.LDAP_STARTTLS:
            conn.start_tls()
        conn.bind()
        return conn

    def _paged_search(self, search_base: str, search_filter: str, attributes: Iterable[str]):
        # Stream results using a paged search to avoid server limits.
        conn = self._connect()
        try:
            for entry in conn.extend.standard.paged_search(
                search_base=search_base,
                search_filter=search_filter,
                search_scope=SUBTREE,
                attributes=list(attributes),
                paged_size=settings.LDAP_PAGE_SIZE,
                generator=True,
            ):
                if entry.get("type") != "searchResEntry":
                    continue
                yield entry.get("attributes", {})
        finally:
            conn.unbind()

    def fetch_users(self) -> list[dict]:
        attributes = [
            "objectSid",
            "distinguishedName",
            "sAMAccountName",
            "displayName",
            "userPrincipalName",
            "mail",
            "userAccountControl",
            "pwdLastSet",
            "lastLogonTimestamp",
            "lockoutTime",
        ]
        search_filter = "(&(objectClass=user)(!(objectClass=computer)))"
        return list(self._paged_search(settings.LDAP_BASE_DN, search_filter, attributes))

    def fetch_computers(self) -> list[dict]:
        attributes = [
            "distinguishedName",
            "name",
            "operatingSystem",
            "operatingSystemVersion",
            "lastLogonTimestamp",
            "dNSHostName",
            "userAccountControl",
            "ipHostNumber",
        ]
        search_filter = "(objectClass=computer)"
        results = list(self._paged_search(settings.LDAP_BASE_DN, search_filter, attributes))
        for entry in results:
            # Normalize ipv4 to a single string when LDAP returns a list.
            ipv4 = entry.get("ipHostNumber")
            if isinstance(ipv4, list):
                ipv4 = ipv4[0] if ipv4 else None
            entry["ipv4"] = ipv4
        return results

    def fetch_groups(self) -> list[dict]:
        attributes = [
            "distinguishedName",
            "cn",
            "description",
            "member",
        ]
        search_filter = "(objectClass=group)"
        return list(self._paged_search(settings.LDAP_BASE_DN, search_filter, attributes))

    def fetch_gpos(self) -> list[dict]:
        attributes = [
            "distinguishedName",
            "cn",
            "displayName",
            "gPCFileSysPath",
            "gPCMachineExtensionNames",
            "gPCUserExtensionNames",
            "gPCWQLFilter",
            "flags",
        ]
        search_filter = "(objectClass=groupPolicyContainer)"
        gpos = []
        for entry in self._paged_search(settings.LDAP_BASE_DN, search_filter, attributes):
            # TODO: Pure LDAP parsing of GPO settings is limited; consider SYSVOL parsing later.
            guid = entry.get("cn")
            name = entry.get("displayName") or entry.get("cn")
            gpos.append(
                {
                    "guid": guid,
                    "name": name,
                    "status": "unknown",
                    "links_json": {
                        "gPCFileSysPath": entry.get("gPCFileSysPath"),
                        "gPCWQLFilter": entry.get("gPCWQLFilter"),
                    },
                    # TODO: settings_hash requires parsing extension names and SYSVOL content.
                    "settings_hash": None,
                }
            )
        return gpos
