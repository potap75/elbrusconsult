"""Helpers for the English/German site.

English lives at the root and German under ``/de/``. Database content keeps its
German text in ``<field>_de`` columns next to the English ones.
"""
from __future__ import annotations

import logging
from typing import Any
from urllib.parse import urlencode

from django.conf import settings
from django.http import HttpRequest
from django.urls import translate_url
from django.utils.translation import get_language

logger = logging.getLogger(__name__)

# Choices for the ``language`` stored on contact messages, subscribers and bookings.
RECORD_LANGUAGES = [("en", "English"), ("de", "German")]


def is_german() -> bool:
    return get_language() == "de"


def current_language() -> str:
    """The active language, as stored on records."""
    return "de" if is_german() else "en"


def tr(obj: Any, field: str) -> Any:
    """Return ``obj.field`` in the active language, falling back to English."""
    english = getattr(obj, field)
    if not is_german():
        return english
    german = getattr(obj, f"{field}_de", "")
    if german:
        return german
    if english:
        logger.warning("No German %s for %s %s", field, type(obj).__name__, obj.pk)
    return english


def default_og_image() -> str:
    """Share image for the active language. The German one has a German tagline."""
    if is_german():
        return settings.SITE_DEFAULT_OG_IMAGE_DE
    return settings.SITE_DEFAULT_OG_IMAGE


def _path_in(request: HttpRequest, code: str) -> str:
    return translate_url(request.path, code)


def language_context(
    request: HttpRequest, *, german_fallback: str | None = None
) -> dict[str, Any]:
    """Build switcher and hreflang links for the current page.

    ``german_fallback`` is where the switcher goes when this page has no German
    version; such a page gets no hreflang links.
    """
    german = is_german()
    live = settings.GERMAN_SITE_LIVE
    context: dict[str, Any] = {
        "LANGUAGE_CODE": get_language() or "en",
        "german_preview": german and not live,
        "language_links": [],
        "hreflang_links": [],
    }
    if not (german or live):
        return context

    paths = {code: _path_in(request, code) for code, _ in settings.LANGUAGES}
    translated = german_fallback is None and paths["en"] != paths["de"]
    if not translated:
        paths["de"] = german_fallback or "/de/"
    query = f"?{urlencode(request.GET, doseq=True)}" if request.GET else ""
    context["language_links"] = [
        {
            "code": code,
            "name": name,
            "url": paths[code] + (query if translated else ""),
            "current": code == context["LANGUAGE_CODE"],
        }
        for code, name in settings.LANGUAGES
    ]
    if live and translated:
        context["hreflang_links"] = [
            {"code": code, "url": f"{settings.SITE_URL}{paths[path_code]}"}
            for code, path_code in (("en", "en"), ("de", "de"), ("x-default", "en"))
        ]
    return context
