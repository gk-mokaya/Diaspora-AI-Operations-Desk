import json
from functools import wraps

from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.http import require_http_methods

from apps.accounts.utils import is_ops_user
from apps.tasks.models import Task, TaskStatusHistory
from apps.tasks.serializers import serialize_task
from apps.tasks.services import create_task_from_request


def api_login_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return JsonResponse({"error": "Authentication required"}, status=401)
        return view_func(request, *args, **kwargs)

    return wrapper


def _parse_body(request):
    if not request.body:
        return {}
    try:
        return json.loads(request.body.decode("utf-8"))
    except json.JSONDecodeError:
        return {}


@api_login_required
@require_http_methods(["GET"])
def task_list_api(request):
    tasks = Task.objects.prefetch_related("entities", "steps", "messages", "status_history", "risk_factors", "timeline_events")
    if not is_ops_user(request.user):
        tasks = tasks.filter(created_by=request.user)
    return JsonResponse({"tasks": [serialize_task(task) for task in tasks]})


@api_login_required
@require_http_methods(["POST"])
def task_create_api(request):
    payload = _parse_body(request)
    raw_request = (payload.get("raw_request") or "").strip()
    if not raw_request:
        return JsonResponse({"error": "raw_request is required"}, status=400)

    returning_customer = bool(payload.get("returning_customer", False))
    task = create_task_from_request(raw_request, returning_customer=returning_customer, created_by=request.user)
    task = Task.objects.prefetch_related("entities", "steps", "messages", "status_history", "risk_factors", "timeline_events").get(pk=task.pk)
    return JsonResponse({"task": serialize_task(task)}, status=201)


@api_login_required
@require_http_methods(["GET"])
def task_detail_api(request, task_id):
    task = get_object_or_404(
        Task.objects.prefetch_related("entities", "steps", "messages", "status_history", "risk_factors", "timeline_events"),
        pk=task_id,
    )
    if not is_ops_user(request.user) and task.created_by_id != request.user.id:
        return JsonResponse({"error": "Insufficient permissions"}, status=403)
    return JsonResponse({"task": serialize_task(task)})


@api_login_required
@require_http_methods(["PATCH", "POST"])
def task_status_api(request, task_id):
    if not is_ops_user(request.user):
        return JsonResponse({"error": "Insufficient permissions"}, status=403)
    task = get_object_or_404(Task, pk=task_id)
    payload = _parse_body(request)
    new_status = payload.get("status")

    if new_status not in Task.StatusChoices.values:
        return JsonResponse({"error": "Invalid status"}, status=400)

    old_status = task.status
    task.status = new_status
    task.save(update_fields=["status", "updated_at"])
    TaskStatusHistory.objects.create(task=task, old_status=old_status, new_status=new_status, note="Status updated from dashboard")

    task = Task.objects.prefetch_related("entities", "steps", "messages", "status_history", "risk_factors", "timeline_events").get(pk=task.pk)
    return JsonResponse({"task": serialize_task(task)})
