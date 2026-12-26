"""Thin service layer so an external provider (Mailchimp/Brevo) can be slotted
in later without touching views."""
from __future__ import annotations

from django.conf import settings
from django.core.mail import EmailMessage
from django.urls import reverse
from django.utils.translation import gettext, override


def send_confirmation_email(subscriber, request) -> None:
    with override(subscriber.language):
        confirm_path = reverse("newsletter-confirm", kwargs={"token": subscriber.token})
        values = {
            "site": settings.SITE_NAME,
            "url": request.build_absolute_uri(confirm_path),
        }
        subject = gettext("Confirm your %(site)s newsletter subscription") % values
        body = (
            gettext(
                "Hi,\n\n"
                "Please confirm your subscription to the %(site)s newsletter "
                "by clicking the link below:\n\n"
                "%(url)s\n\n"
                "If you didn't request this, you can ignore this email.\n"
            )
            % values
        )
    email = EmailMessage(
        subject=subject,
        body=body,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[subscriber.email],
    )
    email.send(fail_silently=True)
