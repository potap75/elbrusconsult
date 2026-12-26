"""Booking in German under /de/schedule/: API, emails, invite and manage page."""
from __future__ import annotations

import json
from datetime import datetime, timezone

import pytest
from core.german_content import load_appointment_types
from django.core import mail
from django.test import Client
from django.utils.translation import override
from icalendar import Calendar

from scheduling.models import AppointmentType, Booking
from scheduling.services.email import format_when, send_cancellation

from .conftest import et_at, future_monday

pytestmark = pytest.mark.django_db


@pytest.fixture
def german_type(discovery_call, weekday_business_hours, settings):
    settings.SCHEDULING_MIN_LEAD_MINUTES = 0
    settings.SCHEDULING_MAX_LEAD_DAYS = 365
    load_appointment_types(AppointmentType)
    discovery_call.refresh_from_db()
    return discovery_call


def _book(prefix: str, hour: int = 10, **extra):
    payload = {
        "appointment_type": "discovery-call",
        "start_at": et_at(future_monday(), hour).isoformat(),
        "name": "Eva O'Test",
        "email": "eva@example.com",
        "customer_timezone": "Europe/Vienna",
        **extra,
    }
    return Client().post(
        f"{prefix}/schedule/api/bookings/",
        data=json.dumps(payload),
        content_type="application/json",
    )


def _parts(message) -> tuple[str, str, str]:
    html = message.alternatives[0][0]
    event = next(
        c for c in Calendar.from_ical(message.attachments[0][1]).walk("VEVENT")
    )
    invite = f"{event['summary']}\n{event['description']}\n{event.get('location', '')}"
    return message.body, html, invite


def test_format_when_uses_customer_time_zone():
    moment = datetime(2027, 1, 4, 14, 0, tzinfo=timezone.utc)
    assert (
        format_when(moment, "America/New_York")
        == "Monday, January 4, 2027 at 09:00 (America/New_York)"
    )
    assert format_when(moment, "") == "Monday, January 4, 2027 at 14:00 (UTC)"
    assert format_when(moment, "../nope") == "Monday, January 4, 2027 at 14:00 (UTC)"
    with override("de"):
        assert (
            format_when(moment, "Europe/Vienna")
            == "Montag, 4. Jänner 2027 um 15:00 Uhr (Europe/Vienna)"
        )


def test_api_answers_in_the_language_of_its_address(german_type):
    def names(prefix):
        url = f"{prefix}/schedule/api/appointment-types/"
        response = Client().get(url, headers={"accept-language": "de"})
        return [t["name"] for t in response.json()["appointment_types"]]

    assert names("") == ["Discovery call"]
    assert names("/de") == ["Erstgespräch"]

    assert _book("", name="").json()["fields"]["name"] == ["This field is required."]
    assert _book("/de", name="").json()["fields"]["name"] == [
        "Dieses Feld ist erforderlich."
    ]
    _book("")
    assert _book("/de").json()["message"].startswith("Dieser Termin")


def test_german_booking_is_german_throughout(german_type):
    response = _book("/de")
    assert response.status_code == 200, response.content
    booking = Booking.objects.get()
    assert booking.language == "de"
    assert response.json()["manage_url"].startswith("/de/schedule/manage/")

    customer, staff = mail.outbox
    assert customer.subject == "[Elbrus Cloud] Termin bestätigt: Erstgespräch"
    body, html, invite = _parts(customer)
    assert "Eva O'Test" in body
    for text in (body, html):
        assert "um 16:00 Uhr (Europe/Vienna)" in text
        assert "/de/schedule/manage/" in text
        assert "Discovery" not in text
    assert "Erstgespräch" in invite
    assert "/de/schedule/manage/" in invite

    assert staff.subject.startswith("[Elbrus Cloud] New booking: Eva")
    assert "Language:    German" in staff.body
    assert "Discovery call" in staff.body
    assert "/de/" not in staff.body

    page = Client().get(response.json()["manage_url"]).content.decode()
    assert "um 16:00 Uhr (Europe/Vienna)" in page
    for text in ("Termin verwalten", "Bestätigt", "Termin absagen"):
        assert text in page
    assert "Discovery" not in page


def test_german_reschedule_and_cancel(german_type):
    token = _book("/de").json()["manage_token"]
    assert _book("/de", hour=11, reschedule_token=token).status_code == 200
    moved = mail.outbox[2]
    assert moved.subject == "[Elbrus Cloud] Termin verschoben: Erstgespräch"
    assert "um 16:00 Uhr" in moved.body and "um 17:00 Uhr" in moved.body

    # Staff cancel from the English admin area; the customer still gets German.
    mail.outbox.clear()
    send_cancellation(Booking.objects.get(status="confirmed"))
    assert mail.outbox[0].subject == "[Elbrus Cloud] Termin abgesagt: Erstgespräch"
    assert "/de/schedule/" in mail.outbox[0].body
    assert mail.outbox[1].subject.startswith("[Elbrus Cloud] Cancelled: ")


def test_english_booking_stays_english(german_type):
    assert _book("").json()["manage_url"].startswith("/schedule/manage/")
    assert Booking.objects.get().language == "en"
    body, html, invite = _parts(mail.outbox[0])
    assert "at 16:00 (Europe/Vienna)" in body
    for text in (body, html, invite):
        assert "/de/" not in text
        assert "Termin" not in text


def test_page_tells_the_calendar_its_language(german_type):
    assert 'data-locale="en"' in Client().get("/schedule/").content.decode()
    german = Client().get("/de/schedule/").content.decode()
    assert 'data-locale="de"' in german
    assert 'data-bookings-url="/de/schedule/api/bookings/"' in german
