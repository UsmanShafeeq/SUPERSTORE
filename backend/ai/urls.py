from django.urls import path
from .views import (
    ChatAPIView,
    ReportAPIView,
    AnalyticsAPIView,
    SearchAPIView,
    HealthCheckView,
)

urlpatterns = [
    # Chat endpoints
    path("chat/", ChatAPIView.as_view(), name="chat"),
    # Report endpoints
    path("reports/", ReportAPIView.as_view(), name="reports"),
    path("reports/<str:report_type>/", ReportAPIView.as_view(), name="report-detail"),
    # Analytics endpoints
    path("analytics/", AnalyticsAPIView.as_view(), name="analytics"),
    # Search endpoint
    path("search/", SearchAPIView.as_view(), name="search"),
    # Health check
    path("health/", HealthCheckView.as_view(), name="health"),
]
