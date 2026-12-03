from django.db import models

# Create your models here.

class Task(models.Model):
    title = models.CharField(max_length=100)
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True) # Stays frozen when Task is edited
    updated_at = models.DateTimeField(auto_now=True)     # Changes every time Task is edited



    def __str__(self):
        return self.title

class ActivityLog(models.Model):
    message = models.CharField(max_length=255)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.timestamp.strftime('%H:%M:%S')} - {self.message}"
