"""The German site under /de/: public, or hidden with GERMAN_SITE_LIVE=False."""
from __future__ import annotations

import ast
import re
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

import polib
import pytest
from blog.models import Category, Post
from contact.models import ContactMessage
from django.apps import apps as django_apps
from django.conf import settings
from django.core import mail
from django.test import Client
from newsletter.models import Subscriber
from pages.models import Service

from core import german_content

LOCALE = Path(settings.LOCALE_PATHS[0]) / "de" / "LC_MESSAGES"
BACKEND = Path(settings.LOCALE_PATHS[0]).parent
PAGES = [
    "/",
    "/about/",
    "/services/",
    "/services/risk/",
    "/services/cloudstart/",
    "/blog/",
    "/blog/cloud-baseline-matters-more/",
    "/contact/",
    "/contact/thanks/",
    "/newsletter/",
    "/schedule/",
    "/impressum/",
]
# English on purpose, linked from German pages.
ENGLISH_ONLY = ("/privacy/", "/terms/", "/sitemap.xml")


class _Links(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[tuple[str, str | None]] = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a" and (attrs.get("href") or "").startswith("/"):
            self.links.append((attrs["href"], attrs.get("hreflang")))


def _get(path: str, **kwargs):
    response = Client().get(path, **kwargs)
    return response, response.content.decode()


def _links(html: str) -> list[tuple[str, str | None]]:
    parser = _Links()
    parser.feed(html)
    return parser.links


@pytest.fixture
def live(settings):
    settings.GERMAN_SITE_LIVE = True


@pytest.fixture
def hidden(settings):
    settings.GERMAN_SITE_LIVE = False


@pytest.mark.parametrize("path", PAGES)
def test_german_pages_are_reachable_but_hidden(seeded_db, hidden, path):
    response, html = _get(f"/de{path}")
    assert response.status_code == 200
    assert '<html lang="de"' in html
    assert 'content="noindex,nofollow"' in html
    assert response["X-Robots-Tag"] == "noindex, nofollow"
    assert 'hreflang="x-default"' not in html


@pytest.mark.parametrize("path", PAGES)
def test_english_pages_do_not_mention_the_hidden_site(seeded_db, hidden, path):
    response, html = _get(path, headers={"accept-language": "de-AT,de;q=0.9"})
    assert response.status_code == 200
    assert '<html lang="en"' in html
    assert "/de/" not in html
    assert "X-Robots-Tag" not in response


def test_hidden_site_is_not_in_sitemap(seeded_db, hidden):
    assert "/de/" not in _get("/sitemap.xml")[1]


@pytest.mark.parametrize("path", PAGES)
def test_live_pages_link_to_each_other(seeded_db, live, path):
    for url in (path, f"/de{path}"):
        response, html = _get(url)
        assert "X-Robots-Tag" not in response
        assert "noindex,nofollow" not in html
        for code, target in (("en", path), ("de", f"/de{path}"), ("x-default", path)):
            assert (
                f'<link rel="alternate" hreflang="{code}" '
                f'href="{settings.SITE_URL}{target}">'
            ) in html
        assert f'<link rel="canonical" href="{settings.SITE_URL}{url}">' in html
        targets = {href for href, lang in _links(html) if lang}
        assert {path, f"/de{path}"} <= targets


def test_live_sitemap_lists_both_languages(seeded_db, live):
    xml = _get("/sitemap.xml")[1]
    for path in ("/", "/services/risk/", "/blog/cloud-baseline-matters-more/"):
        assert f"{path}</loc>" in xml
        assert f"/de{path}</loc>" in xml
    assert "/de/privacy/" not in xml


def test_german_links_stay_in_german(seeded_db):
    """Crawl /de/: every internal link works and stays under /de/."""
    seen: set[str] = set()
    queue = ["/de/"]
    while queue:
        page = queue.pop()
        if page in seen:
            continue
        seen.add(page)
        response, html = _get(page)
        assert response.status_code == 200, page
        if "html" not in response["Content-Type"]:
            continue
        for href, lang in _links(html):
            path = href.split("#")[0].split("?")[0]
            if lang or not path or path.startswith(ENGLISH_ONLY):
                continue
            assert path.startswith("/de/"), f"{href} on {page} leaves the German site"
            queue.append(path)
    assert len(seen) > 15


def test_post_without_german_text_is_not_in_german(seeded_db, live):
    Post.objects.update(title_de="", body_markdown_de="", body_html_de="")
    path = "/blog/cloud-baseline-matters-more/"
    assert Client().get(f"/de{path}").status_code == 404
    _, html = _get(path)
    assert 'rel="alternate" hreflang' not in html
    assert ("/de/blog/", "de") in _links(html)
    assert f"/de{path}" not in _get("/sitemap.xml")[1]


def test_every_seeded_service_is_translated(seeded_db):
    for service in Service.objects.all():
        for field in ("name", "tagline", "summary", "body_markdown"):
            assert getattr(service, f"{field}_de"), f"{service.name}.{field}_de"


def test_loading_german_text_keeps_edits(seeded_db):
    Service.objects.filter(name="Risk").update(name_de="Eigener Name", tagline_de="")
    german_content.load_services(Service)
    risk = Service.objects.get(name="Risk")
    assert risk.name_de == "Eigener Name"
    assert risk.tagline_de == german_content.SERVICES["Risk"]["tagline_de"]


def test_blog_migration_matches_seed(seeded_db):
    post = Post.objects.get()
    seeded = post.body_html_de
    Post.objects.update(body_markdown_de="", body_html_de="")
    german_content.load_blog(
        django_apps.get_model("blog", "Category"), django_apps.get_model("blog", "Post")
    )
    post.refresh_from_db()
    assert post.body_html_de == seeded
    assert "<h2" in seeded
    assert Category.objects.get(slug="cloud-security").name_de == "Cloud-Sicherheit"


def test_compiled_translations_are_current():
    """Run ``manage.py compile_translations`` after editing django.po."""
    po = {e.msgid: e.msgstr for e in polib.pofile(str(LOCALE / "django.po"))}
    mo = {e.msgid: e.msgstr for e in polib.mofile(str(LOCALE / "django.mo"))}
    assert po == mo
    assert all(po.values())
    for msgid, msgstr in po.items():
        placeholders = r"%\(\w+\)s|%%|\{\w*\}"
        assert set(re.findall(placeholders, msgid)) == set(
            re.findall(placeholders, msgstr)
        ), msgid


def test_every_translatable_string_has_german(seeded_db):
    """Strings marked in templates and code must exist in django.po."""
    from django.utils.translation import templatize

    known = {e.msgid for e in polib.pofile(str(LOCALE / "django.po"))}
    missing = set()
    call = re.compile(r"""\bgettext\((u?'(?:[^'\\]|\\.)*'|u?"(?:[^"\\]|\\.)*")\)""")
    block = re.compile(r"""\bgettext\(u?'''(.*?)'''\)|\b_\((u?'[^']*'|u?"[^"]*")\)""", re.S)
    for template in (BACKEND / "templates").rglob("*.html"):
        source = templatize(template.read_text())
        found = [m.strip("u") for m in call.findall(source)]
        found += [a or b for a, b in block.findall(source)]
        for literal in found:
            text = literal.strip("'\"").replace("\\'", "'").replace('\\"', '"')
            text = text.replace("\\n", "\n")
            if text and text not in known:
                missing.add((template.name, text))
    for module in (BACKEND / "apps").rglob("*.py"):
        for node in ast.walk(ast.parse(module.read_text())):
            if (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id in ("_", "gettext", "gettext_lazy", "gettext_noop")
                and isinstance(node.args[0], ast.Constant)
                and node.args[0].value not in known
            ):
                missing.add((module.name, node.args[0].value))
    assert not missing


def test_dates_are_written_out(seeded_db):
    Post.objects.update(published_at=datetime(2026, 1, 9, 12, tzinfo=timezone.utc))
    for path in ("/blog/", "/blog/cloud-baseline-matters-more/"):
        assert "January 9, 2026" in _get(path)[1]
        assert "9. Jänner 2026" in _get(f"/de{path}")[1]


def test_forms_store_the_language(db):
    contact = {"name": "Eva", "email": "eva@example.com", "message": "Hallo zusammen"}
    Client().post("/de/contact/", contact)
    Client().post("/contact/", contact)
    languages = ContactMessage.objects.order_by("id").values_list("language", flat=True)
    assert list(languages) == ["de", "en"]
    assert "Language: German" in mail.outbox[0].body

    mail.outbox.clear()
    Client().post("/de/newsletter/", {"email": "eva@example.com"})
    assert Subscriber.objects.get().language == "de"
    assert "Bestätigen Sie" in mail.outbox[0].subject
    assert "/de/newsletter/confirm/" in mail.outbox[0].body


def test_german_share_image(seeded_db):
    assert "og-default-de.png" in _get("/de/")[1]
    assert "og-default.png" in _get("/")[1]
