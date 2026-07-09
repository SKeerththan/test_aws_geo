from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('trigger/', views.trigger_task, name='trigger-task'),
    path('logs/', views.task_logs, name='task-logs'),
]
