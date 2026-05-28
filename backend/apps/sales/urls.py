from django.urls import path
from .views import SaleListAPIView, SaleDetailAPIView, DashboardAPIView

urlpatterns = [
    path("sales/", SaleListAPIView.as_view(), name="sale-list"),
    path("sales/<int:pk>/", SaleDetailAPIView.as_view(), name="sale-detail"),
    path("dashboard/", DashboardAPIView.as_view(), name="dashboard"),
]
