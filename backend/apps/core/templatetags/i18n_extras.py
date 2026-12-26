"""Template access to translated database fields and dates."""
from django import template
from django.utils import timezone
from django.utils.formats import date_format

from core.i18n import is_german, tr

register = template.Library()
register.filter("tr", tr)


@register.filter
def long_date(value, zone=None) -> str:
    """``December 26, 2026`` or ``26. Dezember 2026``."""
    if not value:
        return ""
    value = timezone.localtime(value, zone)
    if is_german():
        # Austrian German; Django only ships the German month name.
        return date_format(value, "j. F Y").replace("Januar", "Jänner")
    return date_format(value, "F j, Y")
