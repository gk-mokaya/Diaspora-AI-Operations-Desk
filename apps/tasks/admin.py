from django.contrib import admin

from apps.tasks.models import Task, TaskEntity, TaskMessage, TaskRiskFactor, TaskStatusHistory, TaskStep, TaskTimeline


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("task_code", "intent", "risk_score", "risk_level", "assigned_team", "status", "created_at")
    list_filter = ("intent", "risk_level", "status", "assigned_team")
    search_fields = ("task_code", "raw_request", "assigned_team")


admin.site.register(TaskEntity)
admin.site.register(TaskStep)
admin.site.register(TaskMessage)
admin.site.register(TaskStatusHistory)
admin.site.register(TaskRiskFactor)
admin.site.register(TaskTimeline)
