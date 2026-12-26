"""Compile locale/*/LC_MESSAGES/django.po to .mo without the gettext tools."""
from pathlib import Path

import polib
from django.conf import settings
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Compile .po files to the .mo files that are committed and deployed."

    def handle(self, *args, **options) -> None:
        for root in settings.LOCALE_PATHS:
            for po in Path(root).glob("*/LC_MESSAGES/*.po"):
                polib.pofile(str(po)).save_as_mofile(str(po.with_suffix(".mo")))
                self.stdout.write(f"Compiled {po}")
