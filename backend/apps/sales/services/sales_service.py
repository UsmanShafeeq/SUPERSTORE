"""
Sales Service - Handles all sales data operations and analytics
"""

import logging
from typing import Dict, List, Optional, Any
from django.db.models import Sum, Avg, Count, Q, Min, Max
from django.db.models.functions import TruncMonth
from django.utils import timezone
from datetime import datetime, timedelta
from apps.sales.models import Sale

logger = logging.getLogger(__name__)


class SalesService:
    """
    Service for all sales-related operations including analytics,
    filtering, aggregation, and business intelligence.
    """

    @staticmethod
    def get_kpi(
        queryset=None,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None
    ) -> Dict[str, Any]:
        """
        Calculate key performance indicators for sales data.
        
        Args:
            queryset: Optional filtered queryset
            start_date: Start date for filtering
            end_date: End date for filtering
            
        Returns:
            Dictionary containing KPI metrics
        """
        if queryset is None:
            queryset = Sale.objects.all()

        if start_date:
            queryset = queryset.filter(order_date__gte=start_date)
        if end_date:
            queryset = queryset.filter(order_date__lte=end_date)

        aggregates = queryset.aggregate(
            total_sales=Sum("sales"),
            avg_sales=Avg("sales"),
            total_orders=Count("id"),
            min_sales=Min("sales"),
            max_sales=Max("sales"),
        )

        return {
            "total_sales": float(aggregates.get("total_sales") or 0),
            "avg_sales": float(aggregates.get("avg_sales") or 0),
            "total_orders": aggregates.get("total_orders") or 0,
            "min_sales": float(aggregates.get("min_sales") or 0),
            "max_sales": float(aggregates.get("max_sales") or 0),
        }

    @staticmethod
    def get_top_products(
        queryset=None,
        limit: int = 10
    ) -> List[Dict[str, Any]]:
        """
        Get top performing products by sales.
        
        Args:
            queryset: Optional filtered queryset
            limit: Number of products to return
            
        Returns:
            List of top products with sales data
        """
        if queryset is None:
            queryset = Sale.objects.all()

        top_products = queryset.values("product_name", "category").annotate(
            total_sales=Sum("sales"),
            order_count=Count("id"),
            avg_price=Avg("sales")
        ).order_by("-total_sales")[:limit]

        return list(top_products)

    @staticmethod
    def get_sales_by_category(
        queryset=None
    ) -> List[Dict[str, Any]]:
        """
        Get sales aggregated by product category.
        
        Args:
            queryset: Optional filtered queryset
            
        Returns:
            List of sales by category
        """
        if queryset is None:
            queryset = Sale.objects.all()

        category_sales = queryset.values("category").annotate(
            total_sales=Sum("sales"),
            order_count=Count("id"),
            avg_sales=Avg("sales")
        ).order_by("-total_sales")

        return list(category_sales)

    @staticmethod
    def get_sales_by_region(
        queryset=None
    ) -> List[Dict[str, Any]]:
        """
        Get sales aggregated by region.
        
        Args:
            queryset: Optional filtered queryset
            
        Returns:
            List of sales by region
        """
        if queryset is None:
            queryset = Sale.objects.all()

        region_sales = queryset.values("region").annotate(
            total_sales=Sum("sales"),
            order_count=Count("id"),
            avg_sales=Avg("sales")
        ).order_by("-total_sales")

        return list(region_sales)

    @staticmethod
    def get_monthly_sales(
        queryset=None
    ) -> List[Dict[str, Any]]:
        """
        Get sales aggregated by month.
        
        Args:
            queryset: Optional filtered queryset
            
        Returns:
            List of monthly sales
        """
        if queryset is None:
            queryset = Sale.objects.all()

        monthly_sales = queryset.annotate(
            month=TruncMonth("order_date")
        ).values("month").annotate(
            total_sales=Sum("sales"),
            order_count=Count("id"),
            avg_sales=Avg("sales")
        ).order_by("month")

        return list(monthly_sales)

    @staticmethod
    def get_sales_by_segment(
        queryset=None
    ) -> List[Dict[str, Any]]:
        """
        Get sales aggregated by customer segment.
        
        Args:
            queryset: Optional filtered queryset
            
        Returns:
            List of sales by segment
        """
        if queryset is None:
            queryset = Sale.objects.all()

        segment_sales = queryset.values("segment").annotate(
            total_sales=Sum("sales"),
            order_count=Count("id"),
            avg_sales=Avg("sales")
        ).order_by("-total_sales")

        return list(segment_sales)

    @staticmethod
    def filter_sales(
        search_query: Optional[str] = None,
        category: Optional[str] = None,
        region: Optional[str] = None,
        segment: Optional[str] = None,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None,
        min_sales: Optional[float] = None,
        max_sales: Optional[float] = None,
    ) -> Any:
        """
        Apply multiple filters to sales data.
        
        Args:
            search_query: Search in product name or customer name
            category: Filter by category
            region: Filter by region
            segment: Filter by segment
            start_date: Filter sales from this date
            end_date: Filter sales until this date
            min_sales: Minimum sales amount
            max_sales: Maximum sales amount
            
        Returns:
            Filtered queryset
        """
        queryset = Sale.objects.all()

        if search_query:
            queryset = queryset.filter(
                Q(product_name__icontains=search_query) |
                Q(customer_name__icontains=search_query)
            )

        if category:
            queryset = queryset.filter(category__icontains=category)

        if region:
            queryset = queryset.filter(region__icontains=region)

        if segment:
            queryset = queryset.filter(segment__icontains=segment)

        if start_date:
            queryset = queryset.filter(order_date__gte=start_date)

        if end_date:
            queryset = queryset.filter(order_date__lte=end_date)

        if min_sales is not None:
            queryset = queryset.filter(sales__gte=min_sales)

        if max_sales is not None:
            queryset = queryset.filter(sales__lte=max_sales)

        return queryset

    @staticmethod
    def get_sales_forecast(
        queryset=None,
        periods: int = 3
    ) -> List[Dict[str, Any]]:
        """
        Generate simple sales forecast based on recent trends.
        
        Args:
            queryset: Optional filtered queryset
            periods: Number of periods to forecast
            
        Returns:
            List of forecast data
        """
        if queryset is None:
            queryset = Sale.objects.all()

        monthly_sales = SalesService.get_monthly_sales(queryset)

        if len(monthly_sales) < 2:
            return []

        forecasts = []
        sales_values = [m["total_sales"] for m in monthly_sales]
        
        # Simple linear trend
        if len(sales_values) >= 2:
            last_value = float(sales_values[-1])
            prev_value = float(sales_values[-2])
            
            if prev_value > 0:
                growth_rate = (last_value - prev_value) / prev_value
            else:
                growth_rate = 0

            for i in range(1, periods + 1):
                forecasted_value = last_value * (1 + growth_rate)
                forecasts.append({
                    "period": i,
                    "forecasted_sales": forecasted_value,
                    "confidence": 0.75 - (i * 0.05),  # Confidence decreases over time
                })
                last_value = forecasted_value

        return forecasts

    @staticmethod
    def get_sales_insights(
        queryset=None
    ) -> List[Dict[str, Any]]:
        """
        Generate AI insights based on sales data.
        
        Args:
            queryset: Optional filtered queryset
            
        Returns:
            List of insights with type and message
        """
        if queryset is None:
            queryset = Sale.objects.all()

        insights = []
        
        # Get KPIs
        kpi = SalesService.get_kpi(queryset)
        
        # Get regions and products
        regions = SalesService.get_sales_by_region(queryset)
        products = SalesService.get_top_products(queryset, limit=5)
        
        # Insight 1: Overall performance
        if kpi["total_sales"] > 0:
            if kpi["total_sales"] > kpi["avg_sales"] * kpi["total_orders"] * 1.1:
                insights.append({
                    "type": "GROWTH",
                    "message": "📈 Sales are performing above average",
                    "severity": "positive"
                })
            else:
                insights.append({
                    "type": "WARNING",
                    "message": "⚠️ Sales are below expected performance",
                    "severity": "warning"
                })
        
        # Insight 2: Best performing product
        if products:
            best_product = products[0]
            insights.append({
                "type": "TOP_PERFORMER",
                "message": f"⭐ {best_product['product_name']} is your top seller",
                "severity": "positive"
            })
        
        # Insight 3: Regional performance
        if regions:
            best_region = regions[0]
            worst_region = regions[-1]
            insights.append({
                "type": "REGION_ALERT",
                "message": f"🌍 {best_region['region']} leads; {worst_region['region']} needs attention",
                "severity": "neutral"
            })
        
        return insights
