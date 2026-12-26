"""Tests for the analytics + Consent Mode v2 + GTM + consent-banner stack.

Strategy: never hit real third-party endpoints. Render pages under a range
of settings combinations and assert the right markup is or isn't emitted.
"""
from __future__ import annotations

import re

import pytest
from django.conf import settings
from django.test import Client, override_settings
from django.urls import reverse


@pytest.mark.django_db
def test_analytics_partial_renders_nothing_when_no_ids_configured():
    """Default settings = no tag manager IDs = zero third-party requests.

    This is the privacy-by-default contract: a deploy that forgets to set
    GTM_CONTAINER_ID must not leak data to any vendor.
    """
    client = Client()
    response = client.get(reverse("home"))
    body = response.content.decode("utf-8")

    assert "googletagmanager.com/gtm.js" not in body
    assert "googletagmanager.com/gtag/js" not in body
    assert "elbrus-consent" not in body, (
        "Consent banner must not render when no analytics are configured."
    )
    assert "google-site-verification" not in body
    assert "msvalidate.01" not in body


@pytest.mark.django_db
@override_settings(GTM_CONTAINER_ID="GTM-TEST123")
def test_gtm_loader_renders_when_container_id_set():
    client = Client()
    response = client.get(reverse("home"))
    body = response.content.decode("utf-8")

    assert "GTM-TEST123" in body
    assert "googletagmanager.com/gtm.js" in body
    # No noscript iframe: visitors without JS cannot accept the banner.
    assert "googletagmanager.com/ns.html" not in body
    # Consent Mode v2 default must precede GTM so the container sees it on
    # first tick. Look for the consent default call.
    assert 'gtag("consent", "default"' in body
    assert "ad_storage" in body
    # Default is denied (privacy-by-default).
    assert '"denied"' in body
    # Consent banner is rendered (server-side; JS shows/hides it).
    assert 'id="elbrus-consent"' in body


@pytest.mark.django_db
@override_settings(GA4_MEASUREMENT_ID="G-TEST", GTM_CONTAINER_ID="")
def test_ga4_direct_loader_renders_when_gtm_unset():
    """GA4 falls back to direct gtag.js when no GTM container is set."""
    client = Client()
    response = client.get(reverse("home"))
    body = response.content.decode("utf-8")

    assert "googletagmanager.com/gtag/js?id=G-TEST" in body
    assert "googletagmanager.com/gtm.js" not in body


@pytest.mark.django_db
@override_settings(
    GTM_CONTAINER_ID="GTM-TEST123",
    GA4_MEASUREMENT_ID="G-TEST",
)
def test_gtm_and_ga4_direct_both_load_when_configured():
    """Pageviews use direct gtag.js; GTM handles conversion events."""
    client = Client()
    response = client.get(reverse("home"))
    body = response.content.decode("utf-8")

    assert "googletagmanager.com/gtm.js" in body
    assert "GTM-TEST123" in body
    assert "googletagmanager.com/gtag/js?id=G-TEST" in body
    assert 'gtag("config", "G-TEST"' in body


@pytest.mark.django_db
@override_settings(GTM_CONTAINER_ID="GTM-TEST123", CONSENT_DEFAULT_GRANTED=True)
def test_consent_default_can_be_set_to_granted():
    """For non-EEA-restricted deploys we can default consent to granted."""
    client = Client()
    response = client.get(reverse("home"))
    body = response.content.decode("utf-8")

    assert '"granted"' in body
    # When consent defaults to granted, we still always allow analytics +
    # ads. The denied state should NOT appear in the default block.
    consent_block = body[body.index('gtag("consent", "default"'):]
    consent_block = consent_block[: consent_block.index(")")]
    assert "denied" not in consent_block


@pytest.mark.django_db
@override_settings(
    GOOGLE_SITE_VERIFICATION="abc123-google",
    BING_SITE_VERIFICATION="xyz789-bing",
)
def test_search_engine_verification_meta_rendered_when_set():
    client = Client()
    response = client.get(reverse("home"))
    body = response.content.decode("utf-8")

    assert 'name="google-site-verification" content="abc123-google"' in body
    assert 'name="msvalidate.01" content="xyz789-bing"' in body


@pytest.mark.django_db
@override_settings(GTM_CONTAINER_ID="GTM-TEST123")
def test_elbrus_track_shim_is_always_emitted_when_analytics_on():
    """The cross-channel conversion API (window.elbrusTrack) is the only
    correct way for first-party JS / the React island to fire conversions.
    It must be present whenever ANY analytics ID is configured.
    """
    client = Client()
    response = client.get(reverse("home"))
    body = response.content.decode("utf-8")

    assert "window.elbrusTrack" in body


@pytest.mark.django_db
@override_settings(
    LINKEDIN_PARTNER_ID="9255234",
    GTM_CONTAINER_ID="",
    GA4_MEASUREMENT_ID="",
)
def test_linkedin_insight_loader_renders_with_consent_gate():
    client = Client()
    response = client.get(reverse("home"))
    body = response.content.decode("utf-8")

    assert "9255234" in body
    assert "_linkedin_data_partner_ids" in body
    assert "snap.licdn.com/li.lms-analytics/insight.min.js" in body
    assert "elbrusOnConsent(function" in body
    assert 'id="elbrus-consent"' in body


@pytest.mark.django_db
@override_settings(BING_UET_TAG_ID="343256862", GTM_CONTAINER_ID="", GA4_MEASUREMENT_ID="")
def test_bing_uet_loader_renders_with_consent_default():
    client = Client()
    response = client.get(reverse("home"))
    body = response.content.decode("utf-8")

    assert "bat.bing.net/bat.js?ti=" in body
    assert "343256862" in body
    assert "enableAutoSpaTracking" in body
    assert 'window.uetq.push("consent", "default"' in body
    assert 'id="elbrus-consent"' in body


@pytest.mark.django_db
@override_settings(GTM_CONTAINER_ID="GTM-TEST123")
def test_stored_consent_grant_is_restored_before_gtm_loads():
    """A returning visitor's consent grant must be re-applied inline in the
    head, before the GTM loader. GTM processes queued dataLayer events (the
    conversion pushes on thanks pages) at container init - earlier than the
    DOMContentLoaded restore in consent.js - and the container's GA4 event
    tags hard-block while analytics_storage is denied. Regression test for
    the lost generate_lead / book_appointment conversions."""
    client = Client()
    response = client.get(reverse("home"))
    body = response.content.decode("utf-8")

    restore_idx = body.index('window.localStorage.getItem("elb_consent") === "granted"')
    gtm_loader_idx = body.index("googletagmanager.com/gtm.js")
    assert restore_idx < gtm_loader_idx
    restore_block = body[restore_idx : restore_idx + 400]
    assert 'gtag("consent", "update"' in restore_block
    assert "analytics_storage" in restore_block


@pytest.mark.django_db
@override_settings(GTM_CONTAINER_ID="GTM-TEST123")
def test_contact_thanks_page_pushes_lead_conversion():
    """The contact form's thanks page must push a conversion event so GTM
    can map it to a Google Ads / LinkedIn / Meta conversion."""
    client = Client()
    response = client.get(reverse("contact-thanks"))
    body = response.content.decode("utf-8")

    assert "contact_form_submit" in body
    assert '"conversion_type":"lead"' in body or "conversion_type" in body


@pytest.mark.django_db
@override_settings(
    GTM_CONTAINER_ID="GTM-TEST123",
    GA4_MEASUREMENT_ID="G-TEST",
    BING_UET_TAG_ID="343256862",
    LINKEDIN_PARTNER_ID="9255234",
)
def test_every_vendor_loader_waits_for_consent():
    """The privacy notice promises no non-essential tags before consent, so
    each vendor URL may only appear inside an elbrusOnConsent() callback and
    never as a <script src> / <iframe src> the browser fetches by itself."""
    body = Client().get(reverse("home")).content.decode("utf-8")
    scripts = re.findall(r"<script[^>]*>.*?</script>", body, re.S)

    for url in (
        "https://www.googletagmanager.com/gtm.js",
        "https://www.googletagmanager.com/gtag/js",
        "https://bat.bing.net/bat.js",
        "https://snap.licdn.com/li.lms-analytics/insight.min.js",
    ):
        holders = [s for s in scripts if url in s]
        assert len(holders) == 1, url
        assert holders[0].index("elbrusOnConsent(function") < holders[0].index(url)
        assert f'src="{url}' not in body.replace(f'.src="{url}', "")

    assert "googletagmanager.com/ns.html" not in body
    assert body.index("w.elbrusOnConsent =") < body.index("elbrusOnConsent(function")


@pytest.mark.django_db
@override_settings(GTM_CONTAINER_ID="GTM-TEST123", CONSENT_DEFAULT_GRANTED=True)
def test_noscript_gtm_renders_only_with_implied_consent():
    body = Client().get(reverse("home")).content.decode("utf-8")

    assert "googletagmanager.com/ns.html?id=GTM-TEST123" in body


def test_no_multiline_django_comments_in_templates():
    """{# #} only works on one line; a multi-line one is printed to visitors."""
    offenders = [
        f"{path}:{number}"
        for path in (settings.BACKEND_DIR / "templates").rglob("*.*")
        for number, line in enumerate(path.read_text("utf-8").splitlines(), 1)
        if "{#" in re.sub(r"\{#.*?#\}", "", line)
    ]
    assert offenders == []


@pytest.mark.django_db
def test_cookie_settings_link_renders_with_the_banner():
    assert "data-consent-open" not in Client().get(reverse("home")).content.decode()
    with override_settings(GTM_CONTAINER_ID="GTM-TEST123"):
        for name in ("home", "privacy"):
            body = Client().get(reverse(name)).content.decode("utf-8")
            assert "data-consent-open" in body
