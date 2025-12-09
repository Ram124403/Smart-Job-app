# jobs/management/commands/send_job_alerts.py
from django.core.management.base import BaseCommand
from django.conf import settings
from django.core.mail import send_mail
from django.contrib.auth.models import User

from jobs.models import Profile
from jobs.services import search_jobs_from_adzuna


class Command(BaseCommand):
    help = "Send job alert emails using Adzuna API"

    def handle(self, *args, **options):
        profiles = Profile.objects.exclude(job_alert_keywords__isnull=True).exclude(job_alert_keywords__exact="")

        for profile in profiles:
            keywords = profile.job_alert_keywords
            location = profile.job_alert_location or "India"

            jobs = search_jobs_from_adzuna(query=keywords, location=location, page=1, results_per_page=5)

            if not jobs:
                continue

            lines = []
            for job in jobs:
                title = job.get("title")
                company = job.get("company", {}).get("display_name", "Unknown")
                loc = job.get("location", {}).get("display_name", "")
                link = job.get("redirect_url")
                lines.append(f"{title} at {company} – {loc}\n{link}\n")

            body = "\n\n".join(lines)

            send_mail(
                subject=f"New {keywords} jobs in {location}",
                message=body,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[profile.user.email],
                fail_silently=True,
            )

            self.stdout.write(self.style.SUCCESS(f"Sent job alert to {profile.user.username}"))
