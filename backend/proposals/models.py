from django.db import models
from django.contrib.auth.models import User
from projects.models import Project

class Proposal(models.Model):
    title = models.CharField(max_length=200)
    budget = models.IntegerField()
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    freelancer = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.title
