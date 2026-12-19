from django.db import models

# Create your models here.
class Worker(models.Model):
    name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=15)
    skill = models.CharField(max_length=50)
    location = models.CharField(max_length=100)


class Contractor(models.Model):
    name = models.CharField(max_length=100)
    company = models.CharField(max_length=100)
    mobile = models.CharField(max_length=15)
    location = models.CharField(max_length=100)
    workers_required = models.PositiveIntegerField()
