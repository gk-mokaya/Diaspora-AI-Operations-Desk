from django.contrib import admin
from django.urls import include, path
from apps.dashboard.views import dashboard_analytics_api

urlpatterns = [
    path('admin/', admin.site.urls),
    path('auth/', include('apps.accounts.urls')),
    path('', include('apps.dashboard.urls')),
    path('api/tasks/', include('apps.tasks.urls')),
    path('api/dashboard/analytics/', dashboard_analytics_api, name='dashboard-analytics-api'),
]
