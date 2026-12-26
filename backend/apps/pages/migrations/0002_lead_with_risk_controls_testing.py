"""Reorder the live services catalog and add CloudStart.

Deploys run ``migrate`` but not ``seed``, so existing databases get the new
catalog here. Fresh databases have no services yet and are left to ``seed``.
"""
from django.db import migrations

# name: (order, is_featured)
CATALOG = {
    "Risk": (10, True),
    "Controls": (20, True),
    "Testing": (30, True),
    "Cloud Transformation": (50, False),
    "Access": (60, False),
    "Application Security": (70, False),
    "Detection": (80, False),
    "Forensics": (90, False),
    "Recovery": (100, False),
}

CLOUDSTART = {
    "slug": "cloudstart",
    "tagline": "A governed Azure foundation in a day. You approve every change.",
    "summary": (
        "CloudStart designs, builds, and manages a secure Azure landing zone for "
        "small and mid-sized businesses. You see each change before it is applied, "
        "and you own everything we build."
    ),
    "icon": "server-stack",
    "order": 40,
    "is_featured": False,
    "is_published": True,
    "meta_description": (
        "CloudStart builds and manages a secure Azure landing zone for small and "
        "mid-sized businesses. Clear pricing, no lock-in."
    ),
    "body_markdown": (
        "## What you get\n\n"
        "- **A secure Azure foundation.** A landing zone designed for your "
        "business and written as Terraform code.\n"
        "- **Approval before every change.** Our platform proposes a plan. "
        "Nothing is applied until you sign off.\n"
        "- **One dashboard.** See cloud costs and resource health in one place.\n"
        "- **No lock-in.** The Azure subscription, the code, and the "
        "documentation are yours, and they stay yours if you leave.\n\n"
        "## Pricing\n\n"
        "You pay Microsoft directly for Azure. Our fees are separate:\n\n"
        "- **Onboarding:** $1,500 once per landing zone.\n"
        "- **Practitioner:** $99 per month for one landing zone, with one "
        "architecture change per month and email support within two business days.\n"
        "- **Leader:** $299 per month for up to five landing zones, with "
        "unlimited architecture changes, next-business-day email support, and a "
        "quarterly architecture review.\n"
        "- **Managed spend fee, both plans:** 12% of the first $5,000 of monthly "
        "Azure spend, 8% of the next $20,000, and 5% above $25,000.\n\n"
        "For example, a business spending $2,000 a month on Azure pays us $339 a "
        "month on the Practitioner plan.\n\n"
        "## When this fits\n\n"
        "- A customer or investor is asking about your cloud security.\n"
        "- Your servers are due for replacement and you want to move to Azure.\n"
        "- Your current provider's invoices or documentation are unclear.\n\n"
        "Not sure what needs fixing first? Start with a [risk "
        "assessment](/services/risk/)."
    ),
}


def update_catalog(apps, schema_editor):
    Service = apps.get_model("pages", "Service")
    if not Service.objects.exists():
        return
    for name, (order, is_featured) in CATALOG.items():
        Service.objects.filter(name=name).update(order=order, is_featured=is_featured)
    Service.objects.get_or_create(name="CloudStart", defaults=CLOUDSTART)


class Migration(migrations.Migration):

    dependencies = [("pages", "0001_initial")]

    operations = [migrations.RunPython(update_catalog, migrations.RunPython.noop)]
