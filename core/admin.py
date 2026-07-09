from django.contrib import admin
from .models import TaskLog

@admin.register(TaskLog)
class TaskLogAdmin(admin.ModelAdmin):
    list_display = ('id', 'message', 'created_at')
    ordering = ('-created_at',)
