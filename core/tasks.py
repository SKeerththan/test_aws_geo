from celery import shared_task
from django.utils import timezone


@shared_task
def say_hello():
    """Simple one-off task — trigger manually to test Celery is working."""
    from core.models import TaskLog
    msg = f'Hello from Celery at {timezone.now()}'
    TaskLog.objects.create(message=msg)
    return msg


@shared_task
def periodic_ping():
    """Periodic task — runs on a schedule set in Django admin (Celery Beat)."""
    from core.models import TaskLog
    msg = f'Periodic ping at {timezone.now()}'
    TaskLog.objects.create(message=msg)
    return msg
