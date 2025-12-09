from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import timedelta

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    full_name = models.CharField(max_length=150, blank=True, null=True)
    skills = models.CharField(max_length=255, blank=True, null=True)

    # jobs/models.py (inside Profile)
    job_alert_keywords = models.CharField(max_length=200, blank=True, null=True)
    job_alert_location = models.CharField(max_length=200, blank=True, null=True)


    # 🔹 allow bio / work_experience / education to be empty
    bio = models.TextField(blank=True, null=True)
    work_experience = models.TextField(blank=True, null=True)
    education = models.TextField(blank=True, null=True)

    profile_image = models.ImageField(
        upload_to='profiles/',
        default='profiles/default.jpg',
        blank=True,
        null=True,
    )
    resume = models.FileField(
        upload_to='resumes/',
        blank=True,
        null=True,
    )

    def __str__(self):
        return f"{self.user.username} Profile"

class Job(models.Model):
    JOB_TYPE_CHOICES = (
        ('FT', 'Full Time'),
        ('PT', 'Part Time'),
        ('IN', 'Internship'),
        ('CT', 'Contract'),
    )

    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    job_type = models.CharField(max_length=100, blank=True, null=True)  # this one
    salary = models.CharField(max_length=100, blank=True, null=True)
    description = models.TextField()
    requirements = models.TextField(blank=True, null=True)
    posted_at = models.DateTimeField(auto_now_add=True)
    last_date = models.DateField(
        blank=True, 
        null=True,
        help_text="Application deadline (must be from 2025 onwards)"
    )
    
    # New fields for enhanced job display
    company_logo = models.ImageField(
        upload_to='company_logos/',
        blank=True,
        null=True,
        help_text="Company logo image"
    )
    job_image = models.ImageField(
        upload_to='job_images/',
        blank=True,
        null=True,
        help_text="Job banner/carousel image"
    )
    experience_required = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        help_text="e.g., 2-3 years, Fresher, 5+ years"
    )

    def clean(self):
        """Validate that last_date is from 2025 onwards"""
        if self.last_date:
            min_date = timezone.now().replace(year=2025, month=1, day=1).date()
            if self.last_date.year < 2025:
                raise ValidationError({
                    'last_date': '❌ Last date must be from 2025 onwards. Past years are not allowed.'
                })
            if self.last_date < timezone.now().date():
                raise ValidationError({
                    'last_date': '❌ Last date cannot be in the past. Please select a future date.'
                })

    def save(self, *args, **kwargs):
        """Call clean before saving"""
        self.clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class Application(models.Model):
    STATUS_CHOICES = (
        ('APPLIED', 'Applied'),
        ('REVIEW', 'Under Review'),
        ('REJECTED', 'Rejected'),
        ('SELECTED', 'Selected'),
    )

    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='applications')
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    full_name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    experience = models.CharField(max_length=100, blank=True)  # e.g. "Fresher", "2 years"
    resume = models.FileField(upload_to='applications/resumes/', blank=True, null=True)
    cover_letter = models.TextField(blank=True)

    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='APPLIED')
    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} -> {self.job.title}"

# Create your models here.
