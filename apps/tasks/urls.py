from django.urls import path

from apps.tasks import views

urlpatterns = [
    path("", views.task_list_api, name="task-list-api"),
    path("create/", views.task_create_api, name="task-create-api"),
    path("<uuid:task_id>/", views.task_detail_api, name="task-detail-api"),
    path("<uuid:task_id>/status/", views.task_status_api, name="task-status-api"),
]
