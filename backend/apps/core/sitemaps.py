"""Sitemap for static (non-model) views."""
from __future__ import annotations

from typing import Any

from django.conf import settings
from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from .legal import legal_notice_ready


class BilingualSitemap(Sitemap):
    """Lists German pages, with alternates, only once the German site is live."""

    protocol = "https"
    x_default = True

    @property
    def i18n(self) -> bool:
        return settings.GERMAN_SITE_LIVE

    @property
    def alternates(self) -> bool:
        return settings.GERMAN_SITE_LIVE

    def has_german(self, item: Any) -> bool:
        return True

    def get_languages_for_item(self, item: Any) -> list[str]:
        return ["en", "de"] if self.has_german(item) else ["en"]


class StaticViewSitemap(BilingualSitemap):
    """Sitemap of stable, model-less URLs.

    Detail pages backed by models (services, blog posts) live in their own
    sitemaps under their respective apps.
    """

    changefreq = "weekly"
    priority = 0.8
    english_only = {"ads-engine", "privacy", "terms"}

    def items(self) -> list[str]:
        names = [
            "home",
            "about",
            "ads-engine",
            "privacy",
            "terms",
            "services-list",
            "blog-list",
            "contact",
            "newsletter-subscribe",
            "schedule",
        ]
        if legal_notice_ready():
            names.append("legal-notice")
        return names

    def has_german(self, item: str) -> bool:
        return item not in self.english_only

    def location(self, item: str) -> str:
        return reverse(item)
