from django.http import JsonResponse
from django.utils import timezone
from .models import TaskLog
from .tasks import say_hello


def home(request):
    return JsonResponse({
        'status': 'ok',
        'message': 'HarvestHub Test App is running',
        'time': timezone.now().isoformat(),
    })


def trigger_task(request):
    result = say_hello.delay()
    return JsonResponse({
        'status': 'task queued',
        'task_id': result.id,
    })


def task_logs(request):
    logs = list(TaskLog.objects.order_by('-created_at')[:20].values('id', 'message', 'created_at'))
    return JsonResponse({'logs': logs})
