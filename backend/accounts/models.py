from django.contrib.auth.models import User
from django.db import models

class UserProfile(models.Model):
    ROLE_CHOICES = (
        ('client', 'Client'),
        ('freelancer', 'Freelancer'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    skills = models.CharField(max_length=255)
    hourly_rate = models.IntegerField(null=True, blank=True)
    availability = models.CharField(max_length=100)

    def __str__(self):
        return self.user.username
