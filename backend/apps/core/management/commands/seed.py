"""Seed initial content: services + a sample blog post.

Idempotent - safe to re-run. Existing records are updated; nothing is deleted.
"""
from __future__ import annotations

from django.contrib.sites.models import Site
from django.core.management.base import BaseCommand
from django.utils import timezone

from datetime import time

from core.german_content import (
    load_appointment_types,
    load_blog,
    load_services,
)
from blog.models import Category, Post
from newsletter.models import Subscriber  # noqa: F401 (imported for migration safety)
from pages.models import Service
from scheduling.models import AppointmentType, AvailabilityRule

SERVICES = [
    {
        "name": "CloudStart",
        "tagline": (
            "AI-driven Azure setup: a governed foundation in a day. You approve "
            "every change."
        ),
        "summary": (
            "CloudStart is an AI-driven service that designs, builds, and manages a "
            "secure Azure landing zone for small and mid-sized businesses. You see each change before it is applied, "
            "and you own everything we build."
        ),
        "icon": "server-stack",
        "order": 40,
        "is_featured": False,
        "meta_description": (
            "CloudStart is an AI-driven service that builds and manages a secure Azure "
            "landing zone for small and mid-sized businesses. Clear pricing, no lock-in."
        ),
        "body_markdown": (
            "## What you get\n\n"
            "- **A secure Azure foundation.** A landing zone designed for your "
            "business and written as Terraform code.\n"
            "- **Approval before every change.** Our AI-driven platform proposes "
            "a plan. Nothing is applied until you sign off.\n"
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
    },
    {
        "name": "Cloud Transformation",
        "tagline": "One managed network. One team. AI-enabled and always watching.",
        "summary": (
            "We move small and mid-sized businesses off scattered laptops and shadow "
            "IT and onto a single, centrally-managed cloud network - with 24/7 "
            "security monitoring built in. Enterprise-grade visibility, without an "
            "enterprise-sized IT department."
        ),
        "icon": "cloud",
        "order": 50,
        "is_featured": False,
        "body_markdown": (
            "## Why centralize?\n\n"
            "When every laptop, server, and SaaS account lives on its own little "
            "island, your security only works on the days everyone remembers the "
            "rules. We replace that fragile setup with a single, managed cloud "
            "network - the foundation everything else rides on.\n\n"
            "## What you get\n\n"
            "- **One network, end to end.** Every employee device, server, and "
            "cloud workload joins the same managed, segmented network. No more "
            "open coffee-shop Wi-Fi connecting straight to your file server.\n"
            "- **24/7 security monitoring.** Real engineers watch real alerts - "
            "not just a dashboard you have to remember to check. Threats get "
            "triaged, contained, and reported the same day.\n"
            "- **Centralized policies.** Patches, antivirus, encryption, MFA, "
            "password rules - set once, enforced everywhere. New hire on Monday? "
            "They are fully provisioned and protected before lunch.\n"
            "- **A clear bill of health.** Monthly reports tell you exactly "
            "what's online, what's patched, what changed, and what we caught.\n"
            "- **One number to call.** Stolen laptop, phishing scare, ransomware "
            "attempt - you reach a team that already knows your environment.\n\n"
            "## Built for small and mid-sized businesses\n\n"
            "You should not need a Fortune-500 IT department to get Fortune-500 "
            "security. We bring the same controls and monitoring big enterprises "
            "rely on, sized and priced for a 10-250 person company.\n\n"
            "## How it works\n\n"
            "1. **Assess.** A short engagement to map every device, account, and "
            "data flow you have today.\n"
            "2. **Transition.** We migrate your devices and identities into a "
            "managed cloud network on your schedule, without breaking anyone's "
            "day.\n"
            "3. **Operate.** Monitoring, patching, response, and reporting - "
            "handled. You focus on the business.\n\n"
            "## What changes for your team\n\n"
            "Almost nothing - and that's the point. Logins feel the same. Files "
            "are where they were. The difference is what happens behind the "
            "scenes: every device is hardened, every action is logged, and "
            "every alarm is answered."
        ),
    },
    {
        "name": "Risk",
        "tagline": "Identify gaps with AI-assisted analysis. Close them, fast.",
        "summary": (
            "We identify gaps between your required and actual security state and "
            "deliver realistic, prioritized remediation plans that you can execute "
            "as quickly as your business allows."
        ),
        "icon": "shield-exclamation",
        "order": 10,
        "is_featured": True,
        "body_markdown": (
            "## What you get\n\n"
            "- A current-state assessment scoped to your most critical assets.\n"
            "- A security review of the AI tools and systems you use.\n"
            "- A target-state design aligned with NIST CSF / ISO 27001 / CIS controls.\n"
            "- A remediation roadmap with effort, owner, and impact for every item.\n\n"
            "## When this fits\n\n"
            "If you have never had an outside set of eyes on your security posture, "
            "or if a recent audit raised more questions than answers, start here."
        ),
    },
    {
        "name": "Access",
        "tagline": (
            "AI-assisted access reviews. The right people, the right access, every "
            "time."
        ),
        "summary": (
            "Identity and access management protects against external attackers and "
            "insider threats alike. We help you ensure only authorized employees "
            "have exactly the access they need."
        ),
        "icon": "key",
        "order": 60,
        "is_featured": False,
        "body_markdown": (
            "## Capabilities\n\n"
            "- SSO and federated identity design (Entra ID, Okta, Auth0).\n"
            "- Least-privilege policy review and refactoring.\n"
            "- Privileged access management.\n"
            "- Joiner / Mover / Leaver automation."
        ),
    },
    {
        "name": "Controls",
        "tagline": "Tailored policies, AI-assisted design, real protection.",
        "summary": (
            "Cybersecurity services help organizations protect data with tailored "
            "policies and controls. We design custom policies that prevent attacks "
            "without grinding the business to a halt."
        ),
        "icon": "adjustments-horizontal",
        "order": 20,
        "is_featured": True,
        "body_markdown": (
            "We focus on controls that work in your environment, not generic checklists. "
            "Expect specific configurations, runbooks, and clear ownership.\n\n"
            "This includes AI security: rules and safeguards for the AI tools your "
            "team uses and the data they can reach."
        ),
    },
    {
        "name": "Testing",
        "tagline": "AI-driven testing. Find it before they do.",
        "summary": (
            "Identify, treat, and report security vulnerabilities. We prioritize threats "
            "and minimize your attack surface with a steady cadence of testing."
        ),
        "icon": "beaker",
        "order": 30,
        "is_featured": True,
        "body_markdown": (
            "## Engagements\n\n"
            "- External and internal penetration testing.\n"
            "- Cloud configuration reviews (AWS, Azure, GCP).\n"
            "- Application security testing (SAST/DAST/SCA).\n"
            "- Security testing of chatbots, assistants, and other AI systems.\n"
            "- Tabletop exercises."
        ),
    },
    {
        "name": "Detection",
        "tagline": "AI-driven detection. See attacks early. Respond faster.",
        "summary": (
            "We support incident discovery and response, including threat intelligence, "
            "alerting design, and reporting that surfaces real issues without alert fatigue."
        ),
        "icon": "magnifying-glass",
        "order": 80,
        "is_featured": False,
        "body_markdown": (
            "Detection engineering is the work of turning your environment into a sensor. "
            "We help you decide what to log, where to log it, and what to alert on."
        ),
    },
    {
        "name": "Forensics",
        "tagline": "AI-assisted forensics. Investigate. Contain. Learn.",
        "summary": (
            "We establish incident triage and forensics procedures, train staff, and "
            "transfer the knowledge your team needs to operate after the engagement ends."
        ),
        "icon": "finger-print",
        "order": 90,
        "is_featured": False,
        "body_markdown": (
            "## Deliverables\n\n"
            "- An incident response playbook tailored to your environment.\n"
            "- Forensic readiness assessment.\n"
            "- Post-incident reviews that produce durable improvements."
        ),
    },
    {
        "name": "Recovery",
        "tagline": "AI-enabled recovery planning. Bounce back without the bruises.",
        "summary": (
            "Ensure smooth recovery from breaches. We minimize negative impacts so that "
            "the lasting damage to your operations and reputation is contained."
        ),
        "icon": "arrow-path",
        "order": 100,
        "is_featured": False,
        "body_markdown": (
            "Recovery is the part most plans get wrong. We pressure-test yours."
        ),
    },
    {
        "name": "Application Security",
        "tagline": (
            "AI-assisted security scans. Ship secure software, not just fast "
            "software."
        ),
        "summary": (
            "Secure your applications through security scans, result analysis, integration "
            "of security tools into CI/CD, threat modeling, and developer training."
        ),
        "icon": "code-bracket",
        "order": 70,
        "is_featured": False,
        "body_markdown": (
            "## Programs we run\n\n"
            "- Secure SDLC design and rollout.\n"
            "- Threat modeling workshops.\n"
            "- Security reviews of applications that use AI models.\n"
            "- SAST/DAST/SCA tooling selection and integration.\n"
            "- Developer security training tailored to your stack."
        ),
    },
]


APPOINTMENT_TYPES = [
    {
        "slug": "discovery-call",
        "name": "Discovery call",
        "duration_minutes": 30,
        "buffer_after_minutes": 10,
        "description": (
            "A free 30-minute intro call to scope your needs and decide if "
            "we're a good fit. No prep required."
        ),
        "location_instructions": "We'll send a Google Meet link to your email.",
        "order": 10,
    },
    {
        "slug": "deep-dive-consultation",
        "name": "Deep dive consultation",
        "duration_minutes": 60,
        "buffer_after_minutes": 15,
        "description": (
            "A 60-minute working session for an existing scope: architecture "
            "review, incident retrospective, or roadmap planning."
        ),
        "location_instructions": "We'll send a Google Meet link to your email.",
        "order": 20,
    },
]


WEEKDAY_AVAILABILITY = [0, 1, 2, 3, 4, 5, 6]  # Every day
DEFAULT_WORK_START = time(7, 0)
DEFAULT_WORK_END = time(21, 0)


SAMPLE_POST = {
    "title": "Why your cloud baseline matters more than your next tool",
    "slug": "cloud-baseline-matters-more",
    "excerpt": (
        "Most cloud incidents we are called in to investigate trace back to "
        "misconfiguration, not exotic exploits. A solid baseline beats a new tool."
    ),
    "body_markdown": (
        "## The pattern\n\n"
        "After enough incident reviews you start to see the same shape: a "
        "public storage bucket, an over-permissive IAM role, an unrotated key, "
        "a forgotten test environment. The attackers were not sophisticated. "
        "The configuration was.\n\n"
        "## What a baseline buys you\n\n"
        "- Predictable controls across every account and project.\n"
        "- Auditable, version-controlled policies instead of click-ops drift.\n"
        "- A clear line between 'this is broken' and 'this is by design'.\n\n"
        "## Where to start\n\n"
        "1. Pick a reference: CIS Benchmarks, AWS Security Reference Architecture, "
        "   Azure Cloud Adoption Framework.\n"
        "2. Encode the parts that matter to your business in IaC.\n"
        "3. Detect drift continuously, not at audit time.\n\n"
        "Your next tool can wait. Your baseline cannot."
    ),
    "meta_description": (
        "Most cloud breaches come from misconfiguration. Here is why a solid baseline "
        "outperforms any new tool, and where to start building one."
    ),
}


class Command(BaseCommand):
    help = "Seed services + a sample blog post for a brand-new install."

    def handle(self, *args, **options) -> None:
        site = Site.objects.get(pk=1)
        if site.domain in ("example.com", "localhost") or site.name != "Elbrus Cloud":
            site.domain = "elbruscloud.example"
            site.name = "Elbrus Cloud"
            site.save()
            self.stdout.write(self.style.SUCCESS("Updated default Site."))

        created_count = 0
        updated_count = 0
        for index, payload in enumerate(SERVICES):
            obj, created = Service.objects.update_or_create(
                name=payload["name"],
                defaults={
                    "tagline": payload["tagline"],
                    "summary": payload["summary"],
                    "body_markdown": payload["body_markdown"],
                    "icon": payload["icon"],
                    "order": payload["order"],
                    "is_featured": payload["is_featured"],
                    "meta_description": payload.get("meta_description", ""),
                    "is_published": True,
                },
            )
            if created:
                created_count += 1
            else:
                updated_count += 1
        self.stdout.write(
            self.style.SUCCESS(
                f"Services: {created_count} created, {updated_count} updated."
            )
        )

        appt_created = appt_updated = 0
        for payload in APPOINTMENT_TYPES:
            _, created = AppointmentType.objects.update_or_create(
                slug=payload["slug"],
                defaults={
                    "name": payload["name"],
                    "duration_minutes": payload["duration_minutes"],
                    "buffer_after_minutes": payload["buffer_after_minutes"],
                    "description": payload["description"],
                    "location_instructions": payload["location_instructions"],
                    "order": payload["order"],
                    "is_active": True,
                },
            )
            if created:
                appt_created += 1
            else:
                appt_updated += 1
        self.stdout.write(
            self.style.SUCCESS(
                f"Appointment types: {appt_created} created, {appt_updated} updated."
            )
        )

        rule_created = 0
        for weekday in WEEKDAY_AVAILABILITY:
            _, created = AvailabilityRule.objects.get_or_create(
                weekday=weekday,
                start_time=DEFAULT_WORK_START,
                end_time=DEFAULT_WORK_END,
                defaults={"is_active": True},
            )
            if created:
                rule_created += 1
        self.stdout.write(
            self.style.SUCCESS(
                f"Availability rules: {rule_created} created, "
                f"{len(WEEKDAY_AVAILABILITY) - rule_created} already present."
            )
        )

        category, _ = Category.objects.get_or_create(
            slug="cloud-security",
            defaults={
                "name": "Cloud Security",
                "description": "Practical guidance on securing cloud environments.",
            },
        )

        post, post_created = Post.objects.get_or_create(
            slug=SAMPLE_POST["slug"],
            defaults={
                "title": SAMPLE_POST["title"],
                "excerpt": SAMPLE_POST["excerpt"],
                "body_markdown": SAMPLE_POST["body_markdown"],
                "meta_description": SAMPLE_POST["meta_description"],
                "category": category,
                "status": Post.Status.PUBLISHED,
                "published_at": timezone.now(),
                "hero_image_alt": "Snow-capped mountain peak under a clear sky.",
            },
        )
        if post_created:
            self.stdout.write(self.style.SUCCESS(f"Sample post created: {post.title}"))
        else:
            self.stdout.write(f"Sample post already present: {post.title}")

        load_services(Service)
        load_appointment_types(AppointmentType)
        load_blog(Category, Post)

        self.stdout.write(self.style.SUCCESS("Seed complete."))
