from django.urls import path

from apps.dashboard import views

urlpatterns = [
    path("", views.dashboard_page, name="home"),
    path("ops/", views.ops_dashboard_page, name="ops-dashboard"),
    path("dashboard/", views.ops_dashboard_page, name="dashboard"),
    path("tasks/<uuid:task_id>/", views.task_detail_page, name="task-detail-page"),
]
