"""The site leads with Risk, Controls and Testing, with CloudStart second."""
from __future__ import annotations

from datetime import time
from importlib import import_module

import pytest
from django.apps import apps
from django.test import Client
from django.urls import reverse

from core.german_content import load_services
from pages.models import Service
from scheduling.models import AvailabilityRule

LEAD = ["Risk", "Controls", "Testing"]


def test_home_leads_with_core_offer(seeded_db):
    context = Client().get(reverse("home")).context
    assert [s.name for s in context["featured_services"]] == LEAD
    assert context["cloudstart"].name == "CloudStart"
    others = [s.name for s in context["other_services"]]
    assert others and not set(others) & {*LEAD, "CloudStart"}


def test_cloudstart_page_shows_pricing(seeded_db):
    response = Client().get("/services/cloudstart/")
    assert response.status_code == 200
    body = response.content.decode()
    for price in ("$1,500", "$99", "$299"):
        assert price in body


def test_catalog_migration_matches_seed(seeded_db):
    """An existing database ends up with the same catalog as a fresh seed."""
    fields = (
        "name", "slug", "order", "is_featured", "is_published",
        "tagline", "summary", "meta_description", "body_markdown", "icon",
    )
    seeded = list(Service.objects.values(*fields))
    Service.objects.filter(name="CloudStart").delete()
    Service.objects.update(order=5, is_featured=True)

    migration = import_module("pages.migrations.0002_lead_with_risk_controls_testing")
    migration.update_catalog(apps, None)
    # 0002 adds CloudStart with its original text; 0005 brings it up to date.
    load_services(Service)
    import_module("pages.migrations.0005_ai_wording").add_ai_wording(apps, None)
    assert list(Service.objects.values(*fields)) == seeded


@pytest.mark.django_db
def test_hours_migration_replaces_existing_rules():
    old = AvailabilityRule.objects.create(
        weekday=0, start_time=time(9), end_time=time(17), is_active=True
    )
    import_module("scheduling.migrations.0004_daily_booking_hours").set_daily_hours(
        apps, None
    )
    old.refresh_from_db()
    assert not old.is_active
    active = AvailabilityRule.objects.filter(is_active=True)
    assert [(r.weekday, r.start_time, r.end_time) for r in active] == [
        (day, time(7), time(21)) for day in range(7)
    ]


SERVICE_TEXT = (
    "tagline", "summary", "meta_description", "body_markdown",
    "tagline_de", "summary_de", "meta_description_de", "body_markdown_de",
)


def test_every_service_mentions_ai(seeded_db):
    for service in Service.objects.all():
        assert "AI-" in service.tagline, service.name
        assert "KI-gestützt" in service.tagline_de, service.name


def test_ai_wording_migration_matches_seed_and_keeps_edits(seeded_db):
    migration = import_module("pages.migrations.0005_ai_wording")
    seeded = list(Service.objects.order_by("pk").values(*SERVICE_TEXT))
    for name, changes in migration.CHANGES.items():
        service = Service.objects.get(name=name)
        for field, old, new in changes:
            text = getattr(service, field)
            assert text.count(new) == 1, (name, field)
            setattr(service, field, text.replace(new, old))
        service.save()

    # A second run changes nothing.
    for _ in range(2):
        migration.add_ai_wording(apps, None)
        assert list(Service.objects.order_by("pk").values(*SERVICE_TEXT)) == seeded

    Service.objects.filter(name="Risk").update(tagline="Our own words.")
    migration.add_ai_wording(apps, None)
    assert Service.objects.get(name="Risk").tagline == "Our own words."
