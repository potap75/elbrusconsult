"""German text for services and blog content.

Loaded by ``seed`` and by the German content migrations. Only blank
German fields are filled, so edits made in the admin area are never overwritten.
"""
from __future__ import annotations

from typing import Any

SERVICES: dict[str, dict[str, str]] = {
    "Risk": {
        "name_de": "Risikoanalyse",
        "tagline_de": "Lücken mit KI-gestützter Analyse erkennen. Rasch schließen.",
        "summary_de": (
            "Wir ermitteln die Lücken zwischen Ihrem erforderlichen und Ihrem "
            "tatsächlichen Sicherheitsniveau. Sie erhalten einen realistischen "
            "Maßnahmenplan mit klaren Prioritäten, den Sie so schnell umsetzen "
            "können, wie es Ihr Betrieb zulässt."
        ),
        "body_markdown_de": (
            "## Das erhalten Sie\n\n"
            "- Eine Bewertung des Ist-Zustands mit Blick auf Ihre wichtigsten Werte.\n"
            "- Eine Sicherheitsprüfung der KI-Werkzeuge und KI-Systeme, die Sie "
            "einsetzen.\n"
            "- Ein Zielbild, abgestimmt auf NIST CSF, ISO 27001 und CIS Controls.\n"
            "- Einen Maßnahmenplan mit Aufwand, Zuständigkeit und Wirkung für jeden "
            "Punkt.\n\n"
            "## Wann das passt\n\n"
            "Beginnen Sie hier, wenn noch nie jemand von außen auf Ihre Sicherheit "
            "geschaut hat oder wenn ein Audit zuletzt mehr Fragen als Antworten "
            "gebracht hat."
        ),
    },
    "Controls": {
        "name_de": "Sicherheitsmaßnahmen",
        "tagline_de": (
            "Maßgeschneiderte Richtlinien, KI-gestützt entwickelt. Echter Schutz."
        ),
        "summary_de": (
            "Wir schützen Ihre Daten mit Richtlinien und Maßnahmen, die auf Ihr "
            "Unternehmen zugeschnitten sind. Sie verhindern Angriffe, ohne den "
            "Betrieb zu bremsen."
        ),
        "body_markdown_de": (
            "Wir setzen auf Maßnahmen, die in Ihrer Umgebung funktionieren, nicht auf "
            "allgemeine Checklisten. Sie erhalten konkrete Konfigurationen, "
            "Handlungsanleitungen und klare Zuständigkeiten.\n\n"
            "Dazu gehört auch KI-Sicherheit: Regeln und Schutzmaßnahmen für die "
            "KI-Werkzeuge Ihres Teams und die Daten, auf die sie zugreifen können."
        ),
    },
    "Testing": {
        "name_de": "Sicherheitstests",
        "tagline_de": (
            "KI-gestützte Tests. Schwachstellen finden, bevor es andere tun."
        ),
        "summary_de": (
            "Wir finden, beheben und dokumentieren Schwachstellen. Mit regelmäßigen "
            "Tests setzen wir Prioritäten und verkleinern Ihre Angriffsfläche."
        ),
        "body_markdown_de": (
            "## Leistungen\n\n"
            "- Externe und interne Penetrationstests.\n"
            "- Prüfung der Cloud-Konfiguration (AWS, Azure, GCP).\n"
            "- Sicherheitstests für Anwendungen (SAST/DAST/SCA).\n"
            "- Sicherheitstests für Chatbots, KI-Assistenten und andere KI-Systeme.\n"
            "- Planübungen für den Ernstfall."
        ),
    },
    "CloudStart": {
        "name_de": "CloudStart",
        "tagline_de": (
            "KI-gestützter Azure-Aufbau: eine geregelte Umgebung an einem Tag. Sie "
            "geben jede Änderung frei."
        ),
        "summary_de": (
            "CloudStart plant, baut und verwaltet KI-gestützt eine sichere Azure "
            "Landing Zone für kleine und mittlere Unternehmen. Sie sehen jede Änderung, bevor sie "
            "umgesetzt wird, und alles, was wir bauen, gehört Ihnen."
        ),
        "meta_description_de": (
            "CloudStart baut und verwaltet KI-gestützt eine sichere Azure Landing Zone "
            "für kleine und mittlere Unternehmen. Klare Preise, keine Bindung an uns."
        ),
        "body_markdown_de": (
            "## Das erhalten Sie\n\n"
            "- **Eine sichere Azure-Umgebung.** Eine Landing Zone, geplant für Ihr "
            "Unternehmen und als Terraform-Code geschrieben.\n"
            "- **Freigabe vor jeder Änderung.** Unsere KI-gestützte Plattform "
            "schlägt einen Plan vor. Nichts wird umgesetzt, bevor Sie zustimmen.\n"
            "- **Eine Übersicht.** Cloud-Kosten und Zustand der Ressourcen an einem "
            "Ort.\n"
            "- **Keine Bindung.** Das Azure-Abonnement, der Code und die Dokumentation "
            "gehören Ihnen, auch wenn Sie uns verlassen.\n\n"
            "## Preise\n\n"
            "Azure bezahlen Sie direkt an Microsoft. Unsere Gebühren kommen dazu:\n\n"
            "- **Einrichtung:** einmalig 1.500 US-Dollar pro Landing Zone.\n"
            "- **Practitioner:** 99 US-Dollar pro Monat für eine Landing Zone, mit "
            "einer Architekturänderung pro Monat und Support per E-Mail innerhalb von "
            "zwei Werktagen.\n"
            "- **Leader:** 299 US-Dollar pro Monat für bis zu fünf Landing Zones, mit "
            "unbegrenzten Architekturänderungen, Support per E-Mail am nächsten "
            "Werktag und einer Architekturprüfung pro Quartal.\n"
            "- **Gebühr auf verwaltete Ausgaben, beide Pakete:** 12 % der ersten 5.000 "
            "US-Dollar Azure-Kosten pro Monat, 8 % der nächsten 20.000 und 5 % über "
            "25.000 US-Dollar.\n\n"
            "Ein Beispiel: Ein Unternehmen mit 2.000 US-Dollar Azure-Kosten pro Monat "
            "zahlt uns im Paket Practitioner 339 US-Dollar pro Monat.\n\n"
            "## Wann das passt\n\n"
            "- Kunden oder Investoren fragen nach Ihrer Cloud-Sicherheit.\n"
            "- Ihre Server müssen ersetzt werden und Sie möchten auf Azure umsteigen.\n"
            "- Rechnungen oder Dokumentation Ihres jetzigen Anbieters sind unklar.\n\n"
            "Noch unsicher, was zuerst zu tun ist? Beginnen Sie mit einer "
            "[Risikoanalyse](/de/services/risk/)."
        ),
    },
    "Cloud Transformation": {
        "name_de": "Cloud-Transformation",
        "tagline_de": "Ein verwaltetes Netzwerk. Ein Team. KI-gestützt und immer wachsam.",
        "summary_de": (
            "Wir bringen kleine und mittlere Unternehmen von verstreuten Laptops und "
            "Schatten-IT in ein zentral verwaltetes Cloud-Netzwerk – mit "
            "Sicherheitsüberwachung rund um die Uhr. Überblick wie im Großunternehmen, "
            "ohne dessen IT-Abteilung."
        ),
        "body_markdown_de": (
            "## Warum zentralisieren?\n\n"
            "Wenn jeder Laptop, jeder Server und jedes SaaS-Konto eine eigene Insel "
            "ist, funktioniert Ihre Sicherheit nur an Tagen, an denen alle an die "
            "Regeln denken. Wir ersetzen dieses anfällige Gebilde durch ein "
            "verwaltetes Cloud-Netzwerk – die Grundlage für alles Weitere.\n\n"
            "## Das erhalten Sie\n\n"
            "- **Ein durchgängiges Netzwerk.** Alle Geräte, Server und Cloud-Systeme "
            "sind Teil desselben verwalteten, segmentierten Netzwerks. Kein offenes "
            "WLAN im Kaffeehaus mehr, das direkt zu Ihrem Dateiserver führt.\n"
            "- **Sicherheitsüberwachung rund um die Uhr.** Echte Fachleute prüfen echte "
            "Alarme – nicht nur ein Dashboard, an das Sie selbst denken müssen. "
            "Bedrohungen werden am selben Tag bewertet, eingedämmt und gemeldet.\n"
            "- **Zentrale Richtlinien.** Updates, Virenschutz, Verschlüsselung, MFA und "
            "Passwortregeln – einmal festgelegt, überall durchgesetzt. Neue "
            "Mitarbeitende am Montag? Vor dem Mittagessen sind sie eingerichtet und "
            "geschützt.\n"
            "- **Ein klarer Befund.** Monatliche Berichte zeigen, was online ist, was "
            "aktualisiert wurde, was sich geändert hat und was wir entdeckt haben.\n"
            "- **Eine Nummer für alles.** Gestohlener Laptop, Verdacht auf Phishing, "
            "Ransomware – Sie erreichen ein Team, das Ihre Umgebung kennt.\n\n"
            "## Für kleine und mittlere Unternehmen\n\n"
            "Sie sollten keine IT-Abteilung eines Konzerns brauchen, um dessen "
            "Sicherheit zu bekommen. Wir bieten dieselben Maßnahmen und dieselbe "
            "Überwachung, auf die große Unternehmen setzen – in Umfang und Preis "
            "passend für 10 bis 250 Personen.\n\n"
            "## So läuft es ab\n\n"
            "1. **Bewerten.** In einem kurzen Projekt erfassen wir alle Geräte, Konten "
            "und Datenflüsse.\n"
            "2. **Umstellen.** Wir überführen Geräte und Identitäten nach Ihrem "
            "Zeitplan in ein verwaltetes Cloud-Netzwerk, ohne den Arbeitstag zu "
            "stören.\n"
            "3. **Betreiben.** Überwachung, Updates, Reaktion und Berichte übernehmen "
            "wir. Sie kümmern sich um Ihr Geschäft.\n\n"
            "## Was sich für Ihr Team ändert\n\n"
            "Fast nichts – und genau darum geht es. Die Anmeldung fühlt sich gleich an. "
            "Die Dateien sind, wo sie waren. Der Unterschied liegt im Hintergrund: "
            "Jedes Gerät ist gehärtet, jede Aktion wird protokolliert und jeder Alarm "
            "wird beantwortet."
        ),
    },
    "Access": {
        "name_de": "Zugriffsverwaltung",
        "tagline_de": (
            "KI-gestützte Zugriffsprüfungen. Die richtigen Personen, der richtige "
            "Zugriff, jederzeit."
        ),
        "summary_de": (
            "Identitäts- und Zugriffsverwaltung schützt vor Angriffen von außen und von "
            "innen. Wir sorgen dafür, dass nur berechtigte Mitarbeitende genau den "
            "Zugriff haben, den sie brauchen."
        ),
        "body_markdown_de": (
            "## Leistungen\n\n"
            "- Konzept für SSO und föderierte Identitäten (Entra ID, Okta, Auth0).\n"
            "- Prüfung und Überarbeitung nach dem Prinzip der geringsten Rechte.\n"
            "- Verwaltung privilegierter Zugriffe.\n"
            "- Automatisierung bei Eintritt, Wechsel und Austritt von Mitarbeitenden."
        ),
    },
    "Application Security": {
        "name_de": "Anwendungssicherheit",
        "tagline_de": (
            "KI-gestützte Sicherheitsscans. Sichere Software, nicht nur schnelle "
            "Software."
        ),
        "summary_de": (
            "Wir sichern Ihre Anwendungen mit Sicherheitsscans, Auswertung der "
            "Ergebnisse, Sicherheitswerkzeugen in CI/CD, Bedrohungsmodellierung und "
            "Schulungen für Ihr Entwicklungsteam."
        ),
        "body_markdown_de": (
            "## Unsere Programme\n\n"
            "- Aufbau und Einführung eines sicheren Entwicklungsprozesses (Secure "
            "SDLC).\n"
            "- Workshops zur Bedrohungsmodellierung.\n"
            "- Sicherheitsprüfung von Anwendungen, die KI-Modelle nutzen.\n"
            "- Auswahl und Einbindung von Werkzeugen für SAST, DAST und SCA.\n"
            "- Sicherheitsschulungen, abgestimmt auf Ihre Technologien."
        ),
    },
    "Detection": {
        "name_de": "Angriffserkennung",
        "tagline_de": "Angriffe früh erkennen, KI-gestützt. Schneller reagieren.",
        "summary_de": (
            "Wir unterstützen Sie dabei, Vorfälle zu entdecken und zu bewältigen: mit "
            "Bedrohungsinformationen, durchdachten Alarmen und Berichten, die echte "
            "Probleme zeigen, ohne Alarmmüdigkeit zu erzeugen."
        ),
        "body_markdown_de": (
            "Angriffserkennung bedeutet, Ihre Umgebung selbst zum Sensor zu machen. Wir "
            "helfen Ihnen zu entscheiden, was protokolliert wird, wo das geschieht und "
            "wann ein Alarm ausgelöst wird."
        ),
    },
    "Forensics": {
        "name_de": "IT-Forensik",
        "tagline_de": "KI-gestützte Forensik. Untersuchen. Eindämmen. Lernen.",
        "summary_de": (
            "Wir legen Abläufe für Erstbewertung und Forensik fest, schulen Ihre "
            "Mitarbeitenden und geben das Wissen weiter, das Ihr Team nach dem Projekt "
            "braucht."
        ),
        "body_markdown_de": (
            "## Ergebnisse\n\n"
            "- Ein Notfallhandbuch für Sicherheitsvorfälle, abgestimmt auf Ihre "
            "Umgebung.\n"
            "- Eine Bewertung, wie gut Sie auf forensische Untersuchungen vorbereitet "
            "sind.\n"
            "- Nachbesprechungen von Vorfällen, die zu dauerhaften Verbesserungen "
            "führen."
        ),
    },
    "Recovery": {
        "name_de": "Wiederherstellung",
        "tagline_de": "KI-gestützte Notfallplanung. Schnell wieder auf den Beinen.",
        "summary_de": (
            "Wir sorgen für eine geordnete Wiederherstellung nach Sicherheitsvorfällen "
            "und begrenzen den bleibenden Schaden für Betrieb und Ruf."
        ),
        "body_markdown_de": (
            "Bei der Wiederherstellung liegen die meisten Pläne falsch. Wir stellen "
            "Ihren auf die Probe."
        ),
    },
}

APPOINTMENT_TYPES: dict[str, dict[str, str]] = {
    "discovery-call": {
        "name_de": "Erstgespräch",
        "description_de": (
            "Ein kostenloses Gespräch von 30 Minuten: Wir klären Ihren Bedarf und ob "
            "wir zusammenpassen. Keine Vorbereitung nötig."
        ),
        "location_instructions_de": (
            "Sie erhalten einen Link zu Google Meet per E-Mail."
        ),
    },
    "deep-dive-consultation": {
        "name_de": "Vertiefende Beratung",
        "description_de": (
            "Eine Arbeitssitzung von 60 Minuten zu einem bestehenden Thema: "
            "Architekturprüfung, Nachbesprechung eines Vorfalls oder Planung."
        ),
        "location_instructions_de": (
            "Sie erhalten einen Link zu Google Meet per E-Mail."
        ),
    },
}

CATEGORIES: dict[str, dict[str, str]] = {
    "cloud-security": {
        "name_de": "Cloud-Sicherheit",
        "description_de": "Praktische Hinweise zur Absicherung von Cloud-Umgebungen.",
    },
}

POSTS: dict[str, dict[str, str]] = {
    "cloud-baseline-matters-more": {
        "title_de": (
            "Warum Ihre Cloud-Grundkonfiguration wichtiger ist als das nächste Werkzeug"
        ),
        "excerpt_de": (
            "Die meisten Cloud-Vorfälle, die wir untersuchen, gehen auf "
            "Fehlkonfigurationen zurück, nicht auf ausgefallene Angriffe. Eine solide "
            "Grundkonfiguration schlägt jedes neue Werkzeug."
        ),
        "hero_image_alt_de": "Schneebedeckter Berggipfel unter klarem Himmel.",
        "meta_description_de": (
            "Die meisten Sicherheitsvorfälle in der Cloud entstehen durch "
            "Fehlkonfiguration. Warum eine solide Grundkonfiguration mehr bringt als "
            "neue Werkzeuge."
        ),
        "body_markdown_de": (
            "## Das Muster\n\n"
            "Wer genug Vorfälle untersucht hat, erkennt immer dasselbe Bild: ein "
            "öffentlich zugänglicher Speicher, eine IAM-Rolle mit zu vielen Rechten, "
            "ein nie erneuerter Schlüssel, eine vergessene Testumgebung. Die Angreifer "
            "waren nicht raffiniert. Die Konfiguration war das Problem.\n\n"
            "## Was eine Grundkonfiguration bringt\n\n"
            "- Verlässliche Maßnahmen in jedem Konto und jedem Projekt.\n"
            "- Prüfbare, versionierte Richtlinien statt schleichender Änderungen per "
            "Mausklick.\n"
            "- Eine klare Grenze zwischen „das ist defekt“ und „das ist Absicht“.\n\n"
            "## Wo Sie anfangen\n\n"
            "1. Wählen Sie eine Referenz: CIS Benchmarks, AWS Security Reference "
            "Architecture oder Azure Cloud Adoption Framework.\n"
            "2. Setzen Sie die Teile, die für Ihr Unternehmen zählen, als IaC um.\n"
            "3. Erkennen Sie Abweichungen laufend, nicht erst beim Audit.\n\n"
            "Ihr nächstes Werkzeug kann warten. Ihre Grundkonfiguration nicht."
        ),
    },
}


def _fill(model: Any, lookup: str, content: dict[str, dict[str, str]]) -> None:
    for key, fields in content.items():
        for obj in model.objects.filter(**{lookup: key}):
            blank = {f: text for f, text in fields.items() if not getattr(obj, f)}
            if blank:
                model.objects.filter(pk=obj.pk).update(**blank)


def load_services(service_model: Any) -> None:
    _fill(service_model, "name", SERVICES)


def load_appointment_types(appointment_type_model: Any) -> None:
    _fill(appointment_type_model, "slug", APPOINTMENT_TYPES)


def load_blog(category_model: Any, post_model: Any) -> None:
    from core.sanitize import DEFAULT_MARKDOWN_EXTENSIONS, safe_html

    _fill(category_model, "slug", CATEGORIES)
    _fill(post_model, "slug", POSTS)
    # Migration models have no custom save(), so render the HTML here.
    for post in post_model.objects.exclude(body_markdown_de="").filter(body_html_de=""):
        html = safe_html(post.body_markdown_de, extensions=DEFAULT_MARKDOWN_EXTENSIONS)
        post_model.objects.filter(pk=post.pk).update(body_html_de=html)
