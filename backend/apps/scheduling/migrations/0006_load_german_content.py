"""Fill the German appointment types. Deploys run migrations but not ``seed``."""
from django.db import migrations


def load(apps, schema_editor):
    from core.german_content import load_appointment_types

    load_appointment_types(apps.get_model("scheduling", "AppointmentType"))


class Migration(migrations.Migration):
    dependencies = [("scheduling", "0005_german_fields")]
    operations = [migrations.RunPython(load, migrations.RunPython.noop)]
