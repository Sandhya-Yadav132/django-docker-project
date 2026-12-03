from django.contrib import admin
from .models import Task, ActivityLog

# Register your models here.

# admin.site.register(Task)
# admin.site.register(ActivityLog)

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    # 1. Shows these columns directly in the main Tasks list table
    list_display = ('title', 'is_completed', 'created_at', 'updated_at')
    
    # 2. Shows these fields inside the Task edit page (as read-only text)
    readonly_fields = ('created_at', 'updated_at')

@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):
    list_display = ('message', 'timestamp')