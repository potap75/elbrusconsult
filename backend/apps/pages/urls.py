from django.urls import path

from .views import (
    AboutView,
    AdsEngineView,
    HomeView,
    LegalNoticeView,
    PrivacyView,
    ServiceDetailView,
    ServiceListView,
    TermsView,
)

# Not translated: the legal pages need a lawyer's review first, and ads-engine
# is written for Google's app review.
english_only_urlpatterns = [
    path("ads-engine/", AdsEngineView.as_view(), name="ads-engine"),
    path("privacy/", PrivacyView.as_view(), name="privacy"),
    path("terms/", TermsView.as_view(), name="terms"),
]

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("about/", AboutView.as_view(), name="about"),
    path("impressum/", LegalNoticeView.as_view(), name="legal-notice"),
    path("services/", ServiceListView.as_view(), name="services-list"),
    path("services/<slug:slug>/", ServiceDetailView.as_view(), name="service-detail"),
]
