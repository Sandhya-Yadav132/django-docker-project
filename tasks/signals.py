from django.db.models.signals import post_save, post_save, post_delete
from django.dispatch import receiver
from .models import Task, ActivityLog

#1. Log when a brand new task is created
@receiver(post_save, sender=Task)
def log_task_created(sender, instance, created, **kwargs):
    if created:
        ActivityLog.objects.create(message=f"Task '{instance.title}' was created.")


#2. Detect when an existing task changes from incomplete to complete
@receiver(post_save, sender=Task)
def log_task_completed(sender, instance, created, **kwargs):
    if instance.pk: # only check existing tasks (not brand new ones)
        old_task = Task.objects.get(pk=instance.pk)
        if not old_task.is_completed and instance.is_completed:
            ActivityLog.objects.create(message=f"Task '{instance.title}' was marked as completed.")

#3. Log when a task is deleted
@receiver(post_delete, sender=Task)
def log_task_deleted(sender, instance, **kwargs):
    ActivityLog.objects.create(message=f"Task '{instance.title}' was deleted.")