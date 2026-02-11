"""Utility helpers for LDAP attribute normalization."""

from __future__ import annotations

import hashlib
from datetime import datetime, timezone

UAC_ACCOUNT_DISABLE = 0x0002
UAC_DONT_EXPIRE_PASSWORD = 0x10000


def filetime_to_datetime(value: int | str | None) -> datetime | None:
    # Convert Windows FILETIME to UTC datetime.
    if not value:
        return None

    try:
        value_int = int(value)
    except (TypeError, ValueError):
        return None

    if value_int == 0:
        return None

    unix_time = (value_int - 116444736000000000) / 10_000_000
    return datetime.fromtimestamp(unix_time, tz=timezone.utc)


def parse_user_account_control(value: int | str | None) -> dict:
    # Decode common UAC bits to booleans.
    try:
        uac = int(value) if value is not None else 0
    except (TypeError, ValueError):
        uac = 0

    disabled = bool(uac & UAC_ACCOUNT_DISABLE)
    password_never_expires = bool(uac & UAC_DONT_EXPIRE_PASSWORD)
    return {"enabled": not disabled, "password_never_expires": password_never_expires}


def compute_members_hash(member_dns: list[str]) -> str:
    # Stable hash of membership list to detect changes.
    joined = "|".join(sorted(member_dns))
    return hashlib.sha256(joined.encode("utf-8")).hexdigest()


def privileged_group_names() -> set[str]:
    # Common privileged AD groups for quick checks.
    return {
        "Domain Admins",
        "Enterprise Admins",
        "Schema Admins",
        "Administrators",
    }
