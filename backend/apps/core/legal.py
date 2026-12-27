"""Whether the legal notice (Impressum) can be published."""
from __future__ import annotations

from django.conf import settings

REQUIRED = ("name", "address", "representative")


def legal_notice_ready() -> bool:
    return all(settings.LEGAL_NOTICE.get(field) for field in REQUIRED)
