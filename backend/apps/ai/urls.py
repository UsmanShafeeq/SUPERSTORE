from django.urls import path
from .views import ChatAPIView, HealthCheckView

urlpatterns = [
    path("chat/", ChatAPIView.as_view()),
    path("health/", HealthCheckView.as_view()),
]
