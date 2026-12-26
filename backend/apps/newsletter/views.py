from __future__ import annotations

from typing import Any

from core.attribution import get_attribution_snapshot
from core.i18n import current_language
from core.net import get_client_ip
from core.seo import SeoMixin
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.utils import timezone
from django.utils.decorators import method_decorator
from django.utils.translation import gettext_lazy as _
from django.views.generic import FormView, TemplateView
from django_ratelimit.decorators import ratelimit

from .forms import SubscribeForm
from .models import Subscriber
from .services import send_confirmation_email


@method_decorator(
    ratelimit(key="ip", rate="5/h", method="POST", block=True),
    name="post",
)
class SubscribeView(SeoMixin, FormView):
    template_name = "newsletter/subscribe.html"
    form_class = SubscribeForm
    success_url = reverse_lazy("newsletter-pending")
    seo_title = _("Newsletter")
    seo_description = _(
        "Monthly insights from Elbrus Cloud on cloud architecture, identity, "
        "controls, threat detection, and incident response."
    )

    def form_valid(self, form: SubscribeForm) -> HttpResponse:
        email = form.cleaned_data["email"].lower().strip()
        attribution = get_attribution_snapshot(self.request)
        language = current_language()
        subscriber, created = Subscriber.objects.get_or_create(
            email=email,
            defaults={
                "source": "/newsletter/",
                "ip_address": get_client_ip(self.request),
                "attribution": attribution,
                "language": language,
            },
        )
        # If they previously unsubscribed, allow them to re-confirm.
        if subscriber.unsubscribed_at:
            subscriber.unsubscribed_at = None
            subscriber.confirmed_at = None
            subscriber.ip_address = get_client_ip(self.request)
            subscriber.attribution = attribution
            subscriber.language = language
            subscriber.save(
                update_fields=[
                    "unsubscribed_at",
                    "confirmed_at",
                    "ip_address",
                    "attribution",
                    "language",
                ]
            )
        elif not created:
            subscriber.ip_address = get_client_ip(self.request)
            subscriber.attribution = attribution
            subscriber.language = language
            subscriber.save(update_fields=["ip_address", "attribution", "language"])

        if not subscriber.is_confirmed:
            send_confirmation_email(subscriber, self.request)

        return super().form_valid(form)


class SubscribePendingView(SeoMixin, TemplateView):
    template_name = "newsletter/pending.html"
    seo_title = _("Check your inbox")
    seo_robots = "noindex,follow"


class ConfirmView(SeoMixin, TemplateView):
    template_name = "newsletter/confirmed.html"
    seo_title = _("Subscription confirmed")
    seo_robots = "noindex,follow"

    def get(self, request, *args, **kwargs):
        token = kwargs["token"]
        subscriber = get_object_or_404(Subscriber, token=token)
        if not subscriber.confirmed_at:
            subscriber.confirmed_at = timezone.now()
            subscriber.unsubscribed_at = None
            subscriber.save(update_fields=["confirmed_at", "unsubscribed_at"])
        return self.render_to_response(self.get_context_data(subscriber=subscriber))

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        # Treat double-opt-in confirmation as the real conversion event
        # (not the initial form POST). Cleaner Google Ads / Meta data.
        context["dataLayer_events"] = [
            {
                "event": "newsletter_subscribe_confirmed",
                "conversion_type": "subscribe",
            }
        ]
        return context


class UnsubscribeView(SeoMixin, TemplateView):
    template_name = "newsletter/unsubscribed.html"
    seo_title = _("Unsubscribed")
    seo_robots = "noindex,follow"

    def get(self, request, *args, **kwargs):
        token = kwargs["token"]
        subscriber = get_object_or_404(Subscriber, token=token)
        if not subscriber.unsubscribed_at:
            subscriber.unsubscribed_at = timezone.now()
            subscriber.save(update_fields=["unsubscribed_at"])
        return self.render_to_response(self.get_context_data(subscriber=subscriber))
