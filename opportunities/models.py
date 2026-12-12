from django.db import models
from django.contrib.auth.models import User


class Opportunity(models.Model):

    CATEGORY_CHOICES = [
        ('internship', 'Internship'),
        ('attachment', 'Attachment'),
        ('job', 'Job'),
        ('scholarship', 'Scholarship'),
        ('volunteering', 'Volunteering'),
        ('remote_job', 'Remote Job'),
    ]

    title = models.CharField(max_length=200)
    organization = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    location = models.CharField(max_length=200)
    description = models.TextField()
    application_link = models.URLField(blank=True)
    deadline = models.DateField(null=True, blank=True)
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class UserProfile(models.Model):

    ACCOUNT_TYPES = [
        ('student', 'Student'),
        ('graduate', 'Graduate'),
        ('job_seeker', 'Job Seeker'),
        ('professional', 'Experienced Professional'),
        ('employer', 'Employer'),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    account_type = models.CharField(
        max_length=20,
        choices=ACCOUNT_TYPES
    )

    full_name = models.CharField(max_length=200, blank=True)

    university = models.CharField(max_length=200, blank=True)

    course = models.CharField(max_length=200, blank=True)

    skills = models.TextField(blank=True)

    career_interests = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username