"""The site leads with Risk, Controls and Testing, with CloudStart second."""
from __future__ import annotations

from datetime import time
from importlib import import_module

import pytest
from django.apps import apps
from django.test import Client
from django.urls import reverse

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
