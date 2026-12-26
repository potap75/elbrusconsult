"""The legal notice (Impressum) appears only once the company details are set."""
from __future__ import annotations

import pytest
from django.test import Client

DETAILS = {
    "name": "Example LLC",
    "address": ["1 Example Street", "Charlotte, NC 00000", "USA"],
    "representative": "Erika Example",
    "phone": "",
    "register": "",
    "register_number": "",
    "vat_id": "",
}
URLS = ("/impressum/", "/de/impressum/")


def _html(path: str) -> str:
    return Client().get(path).content.decode()


@pytest.mark.parametrize("missing", ["name", "address", "representative"])
def test_hidden_until_required_details_are_set(seeded_db, settings, missing):
    settings.LEGAL_NOTICE = {**DETAILS, missing: ""}
    for url in URLS:
        assert Client().get(url).status_code == 404
    for page in ("/", "/de/", "/sitemap.xml"):
        assert "/impressum/" not in _html(page)


def test_published_and_linked_when_complete(seeded_db, settings):
    settings.LEGAL_NOTICE = DETAILS
    for url, home, label in zip(URLS, ("/", "/de/"), ("Legal notice", "Impressum")):
        assert f'href="{url}">{label}</a>' in _html(home)
        html = _html(url)
        for text in (DETAILS["name"], DETAILS["representative"], *DETAILS["address"]):
            assert text in html
        assert f"mailto:{settings.INFO_EMAIL}" in html
        assert f"{url}</loc>" in _html("/sitemap.xml")
    assert "Vertreten durch" in _html("/de/impressum/")


def test_optional_details_show_only_when_set(db, settings):
    settings.LEGAL_NOTICE = DETAILS
    html = _html("/de/impressum/")
    for label in ("Telefon:", "Registernummer", "Umsatzsteuer"):
        assert label not in html
    settings.LEGAL_NOTICE = {
        **DETAILS,
        "phone": "+1 555 0100",
        "register": "Example Register",
        "register_number": "12345",
    }
    html = _html("/de/impressum/")
    for text in ("Telefon: +1 555 0100", "Example Register", "Registernummer: 12345"):
        assert text in html
