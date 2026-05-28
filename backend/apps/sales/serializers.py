from rest_framework import serializers
from .models import Sale


# =========================
# MAIN MODEL SERIALIZER
# =========================
class SaleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sale
        fields = "__all__"


# =========================
# KPI SERIALIZER
# =========================
class DashboardKPISerializer(serializers.Serializer):
    total_sales = serializers.FloatField(default=0.0)
    avg_sales = serializers.FloatField(default=0.0)
    total_orders = serializers.IntegerField(default=0)


# =========================
# TOP PRODUCTS
# =========================
class TopProductSerializer(serializers.Serializer):
    product_name = serializers.CharField()
    total_sales = serializers.FloatField(default=0.0)


# =========================
# MONTHLY SALES
# =========================
class MonthlySalesSerializer(serializers.Serializer):
    month = serializers.DateField()
    total_sales = serializers.FloatField(default=0.0)


# =========================
# CATEGORY SALES
# =========================
class CategorySalesSerializer(serializers.Serializer):
    category = serializers.CharField()
    total_sales = serializers.FloatField(default=0.0)


# =========================
# REGION SALES
# =========================
class RegionSalesSerializer(serializers.Serializer):
    region = serializers.CharField()
    total_sales = serializers.FloatField(default=0.0)


# =========================
# AI INSIGHTS (IMPROVED)
# =========================
class AIInsightSerializer(serializers.Serializer):
    type = serializers.CharField()  # GROWTH / RISK / WARNING
    message = serializers.CharField()
    value = serializers.FloatField(required=False, allow_null=True)


# =========================
#  FORECASTING (ML READY)
# =========================
class ForecastSerializer(serializers.Serializer):
    period = serializers.CharField()
    predicted_sales = serializers.FloatField(default=0.0)
    confidence_score = serializers.FloatField(default=0.0)
