"""Views for the marketing static pages and Services catalog."""
from __future__ import annotations

from typing import Any

from django.conf import settings
from django.http import Http404
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.utils.translation import get_language, gettext
from django.utils.translation import gettext_lazy as _
from django.views.generic import DetailView, ListView, TemplateView

from core.i18n import tr
from core.legal import legal_notice_ready
from core.sanitize import safe_html
from core.schema import breadcrumb_schema
from core.seo import SeoMixin

from .models import Service


class HomeView(SeoMixin, TemplateView):
    template_name = "pages/home.html"
    seo_title = _("Cloud Architecture & Cybersecurity Consulting")
    seo_description = _(
        "Find your security gaps, put the right controls in place, and test that "
        "they hold. Risk, controls, and testing from senior consultants."
    )

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        published = Service.objects.filter(is_published=True)
        context["featured_services"] = published.filter(is_featured=True)
        context["cloudstart"] = published.filter(slug="cloudstart").first()
        context["other_services"] = published.filter(is_featured=False).exclude(
            slug="cloudstart"
        )
        return context


class AboutView(SeoMixin, TemplateView):
    template_name = "pages/about.html"
    seo_title = _("About Elbrus Cloud")
    seo_description = _(
        "A boutique consultancy focused on cloud architecture and cybersecurity. "
        "Over two decades of experience securing applications, networks, "
        "operations, and data."
    )

    def get_breadcrumbs(self) -> list[dict[str, str]]:
        return [
            {"name": gettext("Home"), "url": reverse("home")},
            {"name": gettext("About"), "url": reverse("about")},
        ]

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["breadcrumb_schema"] = breadcrumb_schema(self.get_breadcrumbs())
        return context


class LegalNoticeView(SeoMixin, TemplateView):
    """Provider details (Impressum) expected by visitors from Austria, Germany
    and Switzerland. Not published until the company details are filled in."""

    template_name = "pages/legal_notice.html"
    seo_title = _("Legal notice")
    seo_description = _("Company details and contact information for Elbrus Cloud.")

    def dispatch(self, request, *args: Any, **kwargs: Any):
        if not legal_notice_ready():
            raise Http404("LEGAL_NOTICE is incomplete")
        return super().dispatch(request, *args, **kwargs)

    def get_breadcrumbs(self) -> list[dict[str, str]]:
        return [
            {"name": gettext("Home"), "url": reverse("home")},
            {"name": gettext("Legal notice"), "url": reverse("legal-notice")},
        ]

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["legal"] = settings.LEGAL_NOTICE
        context["breadcrumb_schema"] = breadcrumb_schema(self.get_breadcrumbs())
        return context


class PrivacyView(SeoMixin, TemplateView):
    template_name = "pages/privacy.html"
    seo_title = "Privacy & Cookie Notice"
    seo_description = (
        "How Elbrus Cloud collects, uses, and protects personal information, "
        "cookies, analytics, and marketing attribution on elbruscloud.com."
    )

    def get_breadcrumbs(self) -> list[dict[str, str]]:
        return [
            {"name": "Home", "url": reverse("home")},
            {"name": "Privacy", "url": reverse("privacy")},
        ]

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["breadcrumb_schema"] = breadcrumb_schema(self.get_breadcrumbs())
        return context


class TermsView(SeoMixin, TemplateView):
    template_name = "pages/terms.html"
    seo_title = "Terms of Service"
    seo_description = (
        "The terms that govern use of elbruscloud.com and engagement of "
        "Elbrus Cloud consulting services, including the advisory phone line."
    )

    def get_breadcrumbs(self) -> list[dict[str, str]]:
        return [
            {"name": "Home", "url": reverse("home")},
            {"name": "Terms of Service", "url": reverse("terms")},
        ]

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["breadcrumb_schema"] = breadcrumb_schema(self.get_breadcrumbs())
        return context


class AdsEngineView(SeoMixin, TemplateView):
    """Public description page for the 'elbruscloud' OAuth application.

    Google OAuth app verification requires the app's home page URL to
    describe the application, explain why it requests Google user data,
    and link to the privacy policy. This page is what we submit as the
    Application home page on the OAuth consent screen.
    """

    template_name = "pages/ads_engine.html"
    seo_title = "Elbrus Ads Engine - Internal Ad-Management Application"
    seo_description = (
        "What the Elbrus Ads Engine application does, which Google data it "
        "accesses via the Google Ads API, and how that data is protected."
    )

    def get_breadcrumbs(self) -> list[dict[str, str]]:
        return [
            {"name": "Home", "url": reverse("home")},
            {"name": "Ads Engine", "url": reverse("ads-engine")},
        ]

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["breadcrumb_schema"] = breadcrumb_schema(self.get_breadcrumbs())
        return context


class ServiceListView(SeoMixin, ListView):
    template_name = "pages/service_list.html"
    model = Service
    context_object_name = "services"
    seo_title = _("Consulting Services")
    seo_description = _(
        "Security risk assessments, controls, and testing from Elbrus Cloud, plus "
        "CloudStart, our managed Azure foundation for growing businesses."
    )

    def get_queryset(self):
        return Service.objects.filter(is_published=True)

    def get_breadcrumbs(self) -> list[dict[str, str]]:
        return [
            {"name": gettext("Home"), "url": reverse("home")},
            {"name": gettext("Services"), "url": reverse("services-list")},
        ]

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["breadcrumb_schema"] = breadcrumb_schema(self.get_breadcrumbs())
        return context


class ServiceDetailView(SeoMixin, DetailView):
    template_name = "pages/service_detail.html"
    model = Service
    context_object_name = "service"
    slug_url_kwarg = "slug"

    def get_queryset(self):
        return Service.objects.filter(is_published=True)

    def get_seo_title(self) -> str:
        return tr(self.object, "name")

    def get_seo_description(self) -> str:
        return self.object.seo_description

    def get_breadcrumbs(self) -> list[dict[str, str]]:
        return [
            {"name": gettext("Home"), "url": reverse("home")},
            {"name": gettext("Services"), "url": reverse("services-list")},
            {"name": tr(self.object, "name"), "url": self.object.get_absolute_url()},
        ]

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["body_html"] = safe_html(
            tr(self.object, "body_markdown"),
            extensions=["extra", "sane_lists", "smarty"],
        )
        context["service_schema"] = {
            "@context": "https://schema.org",
            "@type": "Service",
            "name": tr(self.object, "name"),
            "description": self.object.seo_description,
            "url": f"{settings.SITE_URL}{self.object.get_absolute_url()}",
            "inLanguage": get_language(),
            "provider": {
                "@type": "Organization",
                "name": settings.SITE_NAME,
                "url": settings.SITE_URL,
            },
        }
        context["breadcrumb_schema"] = breadcrumb_schema(self.get_breadcrumbs())
        return context
