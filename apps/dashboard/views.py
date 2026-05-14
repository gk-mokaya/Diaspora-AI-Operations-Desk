from django.db.models import Count
from django.http import HttpResponseForbidden
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods

from apps.accounts.utils import is_ops_user
from apps.tasks.models import Task
from apps.tasks.serializers import serialize_task


def _visible_tasks_for_user(user):
    tasks = Task.objects.prefetch_related("entities", "steps", "messages", "status_history", "risk_factors", "timeline_events")
    if is_ops_user(user):
        return tasks
    return tasks.filter(created_by=user)


def _build_summary(tasks):
    task_list = list(tasks)
    total = len(task_list)
    return {
        "total_tasks": total,
        "pending_tasks": sum(1 for task in task_list if task.status == Task.StatusChoices.PENDING),
        "in_progress_tasks": sum(1 for task in task_list if task.status == Task.StatusChoices.IN_PROGRESS),
        "completed_tasks": sum(1 for task in task_list if task.status == Task.StatusChoices.COMPLETED),
        "high_risk_tasks": sum(1 for task in task_list if task.risk_level == Task.RiskLevelChoices.HIGH),
        "trusted_tasks": sum(1 for task in task_list if task.customer_trust_level == Task.TrustLevelChoices.TRUSTED),
        "avg_confidence": round(sum(task.ai_confidence for task in task_list) / total, 1) if total else 0,
    }


@login_required
@require_http_methods(["GET"])
def dashboard_page(request):
    tasks = _visible_tasks_for_user(request.user)
    summary = _build_summary(tasks)
    return render(
        request,
        "index.html",
        {
            "tasks": tasks,
            "summary": summary,
            "show_management": is_ops_user(request.user),
            "is_ops_user": is_ops_user(request.user),
        },
    )


@login_required
@require_http_methods(["GET"])
def ops_dashboard_page(request):
    if not is_ops_user(request.user):
        return HttpResponseForbidden("You do not have access to the operations dashboard.")

    tasks = _visible_tasks_for_user(request.user)
    summary = _build_summary(tasks)
    return render(
        request,
        "index.html",
        {
            "tasks": tasks,
            "summary": summary,
            "show_management": True,
            "is_ops_user": True,
        },
    )


@login_required
@require_http_methods(["GET"])
def task_detail_page(request, task_id):
    task = get_object_or_404(
        Task.objects.prefetch_related("entities", "steps", "messages", "status_history", "risk_factors", "timeline_events"),
        pk=task_id,
    )
    if not is_ops_user(request.user) and task.created_by_id != request.user.id:
        return HttpResponseForbidden("You do not have access to this task.")

    return render(request, "task_detail.html", {"task": task, "task_data": serialize_task(task), "is_ops_user": is_ops_user(request.user)})


@login_required
@require_http_methods(["GET"])
def dashboard_analytics_api(request):
    tasks = _visible_tasks_for_user(request.user)
    if not is_ops_user(request.user):
        return JsonResponse({"error": "Insufficient permissions"}, status=403)
    return JsonResponse(
        {
            "total_tasks": tasks.count(),
            "pending_tasks": tasks.filter(status=Task.StatusChoices.PENDING).count(),
            "in_progress_tasks": tasks.filter(status=Task.StatusChoices.IN_PROGRESS).count(),
            "completed_tasks": tasks.filter(status=Task.StatusChoices.COMPLETED).count(),
            "high_risk_tasks": tasks.filter(risk_level=Task.RiskLevelChoices.HIGH).count(),
            "trusted_tasks": tasks.filter(customer_trust_level=Task.TrustLevelChoices.TRUSTED).count(),
            "avg_confidence": round(sum(task.ai_confidence for task in tasks) / tasks.count(), 1) if tasks.exists() else 0,
            "by_intent": list(tasks.values("intent").annotate(count=Count("id")).order_by("intent")),
        }
    )
