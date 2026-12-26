"""Fixtures shared by every app."""
import pytest
from django.core.cache import cache
from django.utils import translation


@pytest.fixture(autouse=True)
def isolate_language_and_rate_limits():
    """A request to /de/ leaves the thread in German, and rate limits add up."""
    cache.clear()
    yield
    translation.deactivate()
