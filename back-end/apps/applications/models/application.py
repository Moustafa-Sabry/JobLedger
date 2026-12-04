from django.conf import settings
from django.db import models

class Application(models.Model):
    class Status(models.TextChoices):
        APPLIED = 'applied','Applied'
        REJECTED = 'rejected','Rejected'
        ACCEPTED = 'accepted','Accepted'
        WITHDRAWN = 'WITHDRAWN', 'Withdrawn'
        INTERVIEW = 'INTERVIEW', 'Interview'
    class Workmode(models.TextChoices):
        HYBRID ='HYBRiD','Hybrid'
        REMOTE ='REMOTE','Remote'
        ONSITE ='ONSITE','Onsite'
    class EmploymentType(models.TextChoices):
        FULL_TIME = 'FULL-TIME','Full-time'
        PART_TIME = 'PART-TIME','Part-time'
    class Priority(models.TextChoices):
        HIGH = 'HIGH','High'
        LOW = 'LOW','Low'
        MIDDLE = 'MIDDLE','Middle'
    user=models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='applications'

    )
    jobTitle=models.CharField(max_length=150)

    companyName=models.CharField(max_length=150)

    companyWebsite=models.URLField(blank=True)

    location=models.CharField(max_length=150)

    jobUrl=models.URLField(blank=True)

    jobSource=models.CharField(max_length=150)      #make it an app later

    salary=models.DecimalField(max_digits=10,decimal_places=2,null=True)
    status=models.CharField(
        max_length=20,
        choices=Status.choices,
    )
    employment_Type=models.CharField(
        max_length=20,
        choices=EmploymentType.choices,
    )
    work_mode=models.CharField(
        max_length=20,
        choices=Workmode.choices,
    )
    appliedAt=models.DateField(auto_now_add=True)
    description=models.TextField(blank=True)
    priority=models.CharField(
        max_length=20,
        choices=Priority.choices,
    )
    requirements=models.JSONField(default=list,blank=True)

    def __str__(self):
        return f"{self.jobTitle} at {self.companyName}"
