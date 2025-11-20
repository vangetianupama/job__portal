from django.db import models
import uuid

class Profile(models.Model):
    username = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=200)
    profile_image_url = models.URLField()
    short_bio = models.CharField(max_length=300)

    def __str__(self):
        return self.username

class Job(models.Model):

    EMPLOYMENT_CHOICES = [
        ("FULLTIME", "Full Time"),
        ("PARTTIME", "Part Time"),
        ("FREELANCE", "Freelance"),
        ("INTERNSHIP", "Internship"),
    ]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company_logo_url = models.URLField()
    job_title=models.CharField(max_length=30)
    rating=models.PositiveIntegerField()
    location=models.CharField(max_length=50)
    job_type=models.CharField(max_length=20, choices=EMPLOYMENT_CHOICES)
    package=models.IntegerField()
    description=models.TextField()
    skills = models.JSONField(default=list)
    lift_at_company=models.TextField(default=" ")
    company_image=models.URLField(default=" ")


    def __str__(self):
        return self.job_title
