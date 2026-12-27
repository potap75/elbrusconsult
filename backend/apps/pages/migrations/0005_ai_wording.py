"""Add AI wording to the live services. Deploys run migrations but not ``seed``.

Each entry replaces one exact piece of text, so services edited in the admin
area keep their edits.
"""
from django.db import migrations

# service name: [(field, old text, new text)]
CHANGES = {
    "Risk": [
        (
            "tagline",
            "Identify gaps. Close them, fast.",
            "Identify gaps with AI-assisted analysis. Close them, fast.",
        ),
        (
            "tagline_de",
            "Lücken erkennen. Rasch schließen.",
            "Lücken mit KI-gestützter Analyse erkennen. Rasch schließen.",
        ),
        (
            "body_markdown",
            "scoped to your most critical assets.\n",
            "scoped to your most critical assets.\n"
            "- A security review of the AI tools and systems you use.\n",
        ),
        (
            "body_markdown_de",
            "mit Blick auf Ihre wichtigsten Werte.\n",
            "mit Blick auf Ihre wichtigsten Werte.\n"
            "- Eine Sicherheitsprüfung der KI-Werkzeuge und KI-Systeme, die Sie "
            "einsetzen.\n",
        ),
    ],
    "Controls": [
        (
            "tagline",
            "Tailored policies, real protection.",
            "Tailored policies, AI-assisted design, real protection.",
        ),
        (
            "tagline_de",
            "Maßgeschneiderte Richtlinien, echter Schutz.",
            "Maßgeschneiderte Richtlinien, KI-gestützt entwickelt. Echter Schutz.",
        ),
        (
            "body_markdown",
            "runbooks, and clear ownership.",
            "runbooks, and clear ownership.\n\n"
            "This includes AI security: rules and safeguards for the AI tools your "
            "team uses and the data they can reach.",
        ),
        (
            "body_markdown_de",
            "Handlungsanleitungen und klare Zuständigkeiten.",
            "Handlungsanleitungen und klare Zuständigkeiten.\n\n"
            "Dazu gehört auch KI-Sicherheit: Regeln und Schutzmaßnahmen für die "
            "KI-Werkzeuge Ihres Teams und die Daten, auf die sie zugreifen können.",
        ),
    ],
    "Testing": [
        (
            "tagline",
            "Find it before they do.",
            "AI-driven testing. Find it before they do.",
        ),
        (
            "tagline_de",
            "Schwachstellen finden, bevor es andere tun.",
            "KI-gestützte Tests. Schwachstellen finden, bevor es andere tun.",
        ),
        (
            "body_markdown",
            "(SAST/DAST/SCA).\n",
            "(SAST/DAST/SCA).\n"
            "- Security testing of chatbots, assistants, and other AI systems.\n",
        ),
        (
            "body_markdown_de",
            "(SAST/DAST/SCA).\n",
            "(SAST/DAST/SCA).\n"
            "- Sicherheitstests für Chatbots, KI-Assistenten und andere KI-Systeme.\n",
        ),
    ],
    "CloudStart": [
        (
            "tagline",
            "A governed Azure foundation in a day.",
            "AI-driven Azure setup: a governed foundation in a day.",
        ),
        (
            "tagline_de",
            "Eine geregelte Azure-Umgebung an einem Tag.",
            "KI-gestützter Azure-Aufbau: eine geregelte Umgebung an einem Tag.",
        ),
        (
            "summary",
            "CloudStart designs, builds, and manages",
            "CloudStart is an AI-driven service that designs, builds, and manages",
        ),
        (
            "summary_de",
            "CloudStart plant, baut und verwaltet eine",
            "CloudStart plant, baut und verwaltet KI-gestützt eine",
        ),
        (
            "meta_description",
            "CloudStart builds and manages",
            "CloudStart is an AI-driven service that builds and manages",
        ),
        (
            "meta_description_de",
            "CloudStart baut und verwaltet eine",
            "CloudStart baut und verwaltet KI-gestützt eine",
        ),
        (
            "body_markdown",
            "Our platform proposes a plan.",
            "Our AI-driven platform proposes a plan.",
        ),
        (
            "body_markdown_de",
            "Unsere Plattform schlägt einen Plan vor.",
            "Unsere KI-gestützte Plattform schlägt einen Plan vor.",
        ),
    ],
    "Cloud Transformation": [
        (
            "tagline",
            "One team. Always watching.",
            "One team. AI-enabled and always watching.",
        ),
        (
            "tagline_de",
            "Ein Team. Immer wachsam.",
            "Ein Team. KI-gestützt und immer wachsam.",
        ),
    ],
    "Access": [
        (
            "tagline",
            "The right people, the right access, every time.",
            "AI-assisted access reviews. The right people, the right access, every "
            "time.",
        ),
        (
            "tagline_de",
            "Die richtigen Personen, der richtige Zugriff, jederzeit.",
            "KI-gestützte Zugriffsprüfungen. Die richtigen Personen, der richtige "
            "Zugriff, jederzeit.",
        ),
    ],
    "Application Security": [
        (
            "tagline",
            "Ship secure software, not just fast software.",
            "AI-assisted security scans. Ship secure software, not just fast "
            "software.",
        ),
        (
            "tagline_de",
            "Sichere Software, nicht nur schnelle Software.",
            "KI-gestützte Sicherheitsscans. Sichere Software, nicht nur schnelle "
            "Software.",
        ),
        (
            "body_markdown",
            "- Threat modeling workshops.\n",
            "- Threat modeling workshops.\n"
            "- Security reviews of applications that use AI models.\n",
        ),
        (
            "body_markdown_de",
            "- Workshops zur Bedrohungsmodellierung.\n",
            "- Workshops zur Bedrohungsmodellierung.\n"
            "- Sicherheitsprüfung von Anwendungen, die KI-Modelle nutzen.\n",
        ),
    ],
    "Detection": [
        (
            "tagline",
            "See attacks early. Respond faster.",
            "AI-driven detection. See attacks early. Respond faster.",
        ),
        (
            "tagline_de",
            "Angriffe früh erkennen. Schneller reagieren.",
            "Angriffe früh erkennen, KI-gestützt. Schneller reagieren.",
        ),
    ],
    "Forensics": [
        (
            "tagline",
            "Investigate. Contain. Learn.",
            "AI-assisted forensics. Investigate. Contain. Learn.",
        ),
        (
            "tagline_de",
            "Untersuchen. Eindämmen. Lernen.",
            "KI-gestützte Forensik. Untersuchen. Eindämmen. Lernen.",
        ),
    ],
    "Recovery": [
        (
            "tagline",
            "Bounce back without the bruises.",
            "AI-enabled recovery planning. Bounce back without the bruises.",
        ),
        (
            "tagline_de",
            "Schnell wieder auf den Beinen.",
            "KI-gestützte Notfallplanung. Schnell wieder auf den Beinen.",
        ),
    ],
}


def add_ai_wording(apps, schema_editor):
    Service = apps.get_model("pages", "Service")
    for name, changes in CHANGES.items():
        service = Service.objects.filter(name=name).first()
        if service is None:
            continue
        fields = {}
        for field, old, new in changes:
            text = getattr(service, field)
            if old in text and new not in text:
                fields[field] = text.replace(old, new, 1)
        if fields:
            Service.objects.filter(pk=service.pk).update(**fields)


class Migration(migrations.Migration):
    dependencies = [("pages", "0004_load_german_content")]
    operations = [migrations.RunPython(add_ai_wording, migrations.RunPython.noop)]
