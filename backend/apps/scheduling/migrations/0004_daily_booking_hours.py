"""Open booking 07:00-21:00 company time, every day of the week.

Deploys run ``migrate`` but not ``seed``, so existing databases get the new
hours here. Previous rules are deactivated, not deleted. Fresh databases have
no rules yet and are left to ``seed``.
"""
from datetime import time

from django.db import migrations

OPENS = time(7, 0)
CLOSES = time(21, 0)


def set_daily_hours(apps, schema_editor):
    AvailabilityRule = apps.get_model("scheduling", "AvailabilityRule")
    if not AvailabilityRule.objects.exists():
        return
    AvailabilityRule.objects.update(is_active=False)
    for weekday in range(7):
        AvailabilityRule.objects.create(
            weekday=weekday, start_time=OPENS, end_time=CLOSES, is_active=True
        )


class Migration(migrations.Migration):

    dependencies = [
        ("scheduling", "0003_booking_attribution_bookinginquiry_attribution"),
    ]

    operations = [migrations.RunPython(set_daily_hours, migrations.RunPython.noop)]
