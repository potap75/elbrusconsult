"""Fill the German blog text. Deploys run migrations but not ``seed``."""
from django.db import migrations


def load(apps, schema_editor):
    from core.german_content import load_blog

    load_blog(apps.get_model("blog", "Category"), apps.get_model("blog", "Post"))


class Migration(migrations.Migration):
    dependencies = [("blog", "0002_german_fields")]
    operations = [migrations.RunPython(load, migrations.RunPython.noop)]
