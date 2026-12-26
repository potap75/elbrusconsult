"""Top-level URL configuration for Elbrus Cloud."""
from __future__ import annotations

from django.conf import settings
from django.conf.urls.i18n import i18n_patterns
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path
from django.views.generic import TemplateView

from blog.feeds import LatestPostsFeed
from blog.sitemaps import BlogPostSitemap
from core.sitemaps import StaticViewSitemap
from pages.sitemaps import ServiceSitemap
from pages.urls import english_only_urlpatterns

sitemaps = {
    "static": StaticViewSitemap,
    "services": ServiceSitemap,
    "blog": BlogPostSitemap,
}

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include(english_only_urlpatterns)),
    # SEO
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="sitemap"),
    path("robots.txt", include("robots.urls")),
    # Health
    path(
        "healthz",
        TemplateView.as_view(
            template_name="healthz.txt", content_type="text/plain"
        ),
        name="healthz",
    ),
]

# English at the root, German under /de/. The booking API is included on purpose:
# the page calls the API at its own prefix, so replies come in its language.
urlpatterns += i18n_patterns(
    path("", include("pages.urls")),
    path("blog/", include("blog.urls")),
    path("contact/", include("contact.urls")),
    path("newsletter/", include("newsletter.urls")),
    path("schedule/", include("scheduling.urls")),
    path("feed/", LatestPostsFeed(), name="blog-feed"),
    prefix_default_language=False,
)

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    try:
        import debug_toolbar  # noqa: F401

        urlpatterns += [path("__debug__/", include("debug_toolbar.urls"))]
    except ImportError:
        pass
