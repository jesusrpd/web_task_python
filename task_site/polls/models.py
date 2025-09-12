from django.db import models
import datetime
from django.utils import timezone

# Create your models here.
class Task(models.Model):
    title = models.CharField(max_length=20)
    description = models.CharField(max_length=100)
    priority = models.Choices("Low", "Medium", "Hard")
    date_created = models.DateTimeField("date published")

    def __str__(self):
        return self.title
    
    def was_published_recently(self):
        return self.date_created >= timezone.now() - datetime.timedelta(days=1)

class User(models.Model):
    name = models.CharField(max_length=20)
    email = models.CharField(max_length=200)
    password = models.CharField(max_length=200)
    tasks = models.ForeignKey(Task, on_delete=models.CASCADE)

    def __str__(self):
        return self.name