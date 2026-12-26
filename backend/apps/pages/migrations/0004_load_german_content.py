"""Fill the German service text. Deploys run migrations but not ``seed``."""
from django.db import migrations


def load(apps, schema_editor):
    from core.german_content import load_services

    load_services(apps.get_model("pages", "Service"))


class Migration(migrations.Migration):
    dependencies = [("pages", "0003_german_fields")]
    operations = [migrations.RunPython(load, migrations.RunPython.noop)]
