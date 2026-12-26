"""Send confirmation / cancellation / reschedule emails for bookings.

Each helper builds a multipart email with text + HTML bodies and attaches
a ``.ics`` calendar invite. The ``.ics`` uses the booking's ``manage_token``
as a stable UID so a follow-up CANCEL or updated REQUEST replaces the same
event in the customer's calendar.
"""
from __future__ import annotations

import logging
from datetime import datetime, timezone
from typing import Literal
from zoneinfo import ZoneInfo

from core.i18n import is_german, tr
from core.templatetags.i18n_extras import long_date
from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils.formats import date_format
from django.utils.translation import gettext, gettext_noop, override
from icalendar import Calendar, Event, vCalAddress, vText

from ..models import Booking

logger = logging.getLogger(__name__)

IcsMethod = Literal["REQUEST", "CANCEL"]


def _absolute_url(path: str) -> str:
    base = settings.SITE_URL.rstrip("/")
    if path.startswith("http"):
        return path
    return f"{base}{path}"


def format_when(moment: datetime, timezone_name: str) -> str:
    """Date and time in the customer's time zone and the active language.

    ``Monday, January 4, 2027 at 09:00 (America/New_York)`` or
    ``Montag, 4. Jänner 2027 um 15:00 Uhr (Europe/Vienna)``.
    """
    try:
        zone = ZoneInfo(timezone_name)
    except (ValueError, OSError):  # Empty, unknown or malformed name.
        zone, timezone_name = ZoneInfo("UTC"), "UTC"
    local = moment.astimezone(zone)
    day = f"{date_format(local, 'l')}, {long_date(local, zone)}"
    clock = f"um {local:%H:%M} Uhr" if is_german() else f"at {local:%H:%M}"
    return f"{day} {clock} ({timezone_name})"


def build_ics(booking: Booking, *, method: IcsMethod = "REQUEST", sequence: int = 0) -> bytes:
    """Build an RFC-5545 calendar payload for ``booking`` in the active language."""
    names = {
        "type": tr(booking.appointment_type, "name"),
        "site": settings.SITE_NAME,
    }
    cal = Calendar()
    cal.add("prodid", f"-//{settings.SITE_NAME}//Scheduling//{'DE' if is_german() else 'EN'}")
    cal.add("version", "2.0")
    cal.add("method", method)

    event = Event()
    event.add("uid", f"{booking.manage_token}@{settings.SITE_DOMAIN}")
    event.add("dtstamp", datetime.now(tz=timezone.utc))
    event.add("dtstart", booking.start_at)
    event.add("dtend", booking.end_at)
    event.add("summary", "{site}: {type}".format(**names))
    event.add("sequence", sequence)
    if method == "CANCEL":
        event.add("status", "CANCELLED")
    else:
        event.add("status", "CONFIRMED")

    description_lines = [
        gettext("%(type)s with %(site)s.") % names,
    ]
    if booking.appointment_type.description:
        description_lines.append(tr(booking.appointment_type, "description"))
    if booking.notes:
        description_lines.append("")
        description_lines.append(gettext("Customer notes:"))
        description_lines.append(booking.notes)
    description_lines.append("")
    description_lines.append(
        gettext("Manage this booking: %(url)s")
        % {"url": _absolute_url(booking.get_manage_url())}
    )
    event.add("description", "\n".join(description_lines))

    if booking.appointment_type.location_instructions:
        event.add("location", tr(booking.appointment_type, "location_instructions"))

    organizer = vCalAddress(f"MAILTO:{settings.INFO_EMAIL}")
    organizer.params["cn"] = vText(settings.SITE_NAME)
    event["organizer"] = organizer

    attendee = vCalAddress(f"MAILTO:{booking.email}")
    attendee.params["cn"] = vText(booking.name)
    attendee.params["partstat"] = vText("ACCEPTED" if method == "REQUEST" else "DECLINED")
    attendee.params["role"] = vText("REQ-PARTICIPANT")
    event.add("attendee", attendee, encode=0)

    cal.add_component(event)
    return cal.to_ical()


def _send(
    booking: Booking,
    *,
    subject: str,
    template_base: str,
    context: dict,
    to: list[str],
    reply_to: list[str] | None = None,
    ics_bytes: bytes | None = None,
    ics_method: IcsMethod = "REQUEST",
) -> None:
    folder = "scheduling/emails/de" if is_german() else "scheduling/emails"
    text_body = render_to_string(f"{folder}/{template_base}.txt", context)
    html_body = render_to_string(f"{folder}/{template_base}.html", context)
    msg = EmailMultiAlternatives(
        subject=subject,
        body=text_body,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=to,
        reply_to=reply_to,
    )
    msg.attach_alternative(html_body, "text/html")
    if ics_bytes is not None:
        msg.attach(
            filename="invite.ics",
            content=ics_bytes,
            mimetype=f"text/calendar; charset=utf-8; method={ics_method}",
        )
    try:
        msg.send(fail_silently=False)
    except Exception:  # noqa: BLE001
        logger.exception("Failed to send scheduling email '%s' to %s", subject, to)


def _booking_context(booking: Booking) -> dict:
    return {
        "booking": booking,
        "when": format_when(booking.start_at, booking.customer_timezone),
        "site_name": settings.SITE_NAME,
        "site_url": _absolute_url(reverse("home")).rstrip("/"),
        "manage_url": _absolute_url(booking.get_manage_url()),
        "cancel_url": _absolute_url(booking.get_cancel_url()),
        "reschedule_url": _absolute_url(booking.get_reschedule_url()),
        "schedule_url": _absolute_url(reverse("schedule")),
    }


def _send_customer(
    booking: Booking,
    *,
    subject: str,
    template_base: str,
    ics_method: IcsMethod = "REQUEST",
    sequence: int = 0,
    old_booking: Booking | None = None,
) -> None:
    """Email the customer in the language they booked in.

    ``subject`` is an English msgid with ``%(site)s`` and ``%(type)s``.
    """
    with override(booking.language):
        context = _booking_context(booking)
        if old_booking is not None:
            context["old_when"] = format_when(
                old_booking.start_at, booking.customer_timezone
            )
        _send(
            booking,
            subject=gettext(subject)
            % {
                "site": settings.SITE_NAME,
                "type": tr(booking.appointment_type, "name"),
            },
            template_base=template_base,
            context=context,
            to=[booking.email],
            reply_to=[settings.CONTACT_RECIPIENT_EMAIL],
            ics_bytes=build_ics(booking, method=ics_method, sequence=sequence),
            ics_method=ics_method,
        )


def _send_staff(
    booking: Booking,
    *,
    label: str,
    template_base: str = "staff_notification",
    ics_method: IcsMethod = "REQUEST",
    sequence: int = 0,
) -> None:
    """Email the team, always in English."""
    with override("en"):
        _send(
            booking,
            subject=(
                f"[{settings.SITE_NAME}] {label}: {booking.name}"
                f" - {booking.appointment_type.name}"
            ),
            template_base=template_base,
            context=_booking_context(booking),
            to=[settings.CONTACT_RECIPIENT_EMAIL],
            reply_to=[booking.email],
            ics_bytes=build_ics(booking, method=ics_method, sequence=sequence),
            ics_method=ics_method,
        )


def send_confirmation(booking: Booking) -> None:
    """Email the customer (with .ics) and notify staff."""
    _send_customer(
        booking,
        subject=gettext_noop("[%(site)s] Booking confirmed: %(type)s"),
        template_base="booking_confirmed",
    )
    _send_staff(booking, label="New booking")


def send_cancellation(booking: Booking) -> None:
    """Email customer + staff that the booking is cancelled."""
    _send_customer(
        booking,
        subject=gettext_noop("[%(site)s] Booking cancelled: %(type)s"),
        template_base="booking_cancelled",
        ics_method="CANCEL",
        sequence=1,
    )
    _send_staff(
        booking,
        label="Cancelled",
        template_base="staff_cancellation",
        ics_method="CANCEL",
        sequence=1,
    )


def send_reschedule(old_booking: Booking, new_booking: Booking) -> None:
    """Send a single 'rescheduled' email with the invite for the new time."""
    _send_customer(
        new_booking,
        subject=gettext_noop("[%(site)s] Booking rescheduled: %(type)s"),
        template_base="booking_rescheduled",
        old_booking=old_booking,
    )
    _send_staff(new_booking, label="Rescheduled")
