"""
Analytics Service - Database analysis and KPI generation
"""

from django.db.models import Sum, Avg, Count, Max, Min, Q
from apps.sales.models import Sale
from datetime import datetime, timedelta


class AnalyticsService:
    """Service for analyzing sales data and generating business insights"""

    @staticmethod
    def get_total_sales():
        """Get total sales amount"""
        result = Sale.objects.aggregate(total=Sum("sales"))
        return result["total"] or 0

    @staticmethod
    def get_sales_count():
        """Get total number of sales records"""
        return Sale.objects.count()

    @staticmethod
    def get_average_sale():
        """Get average sale amount"""
        result = Sale.objects.aggregate(avg=Avg("sales"))
        return round(result["avg"] or 0, 2)

    @staticmethod
    def get_sales_by_category():
        """Get sales breakdown by category"""
        sales = (
            Sale.objects.values("category")
            .annotate(
                total_sales=Sum("sales"), count=Count("id"), avg_sales=Avg("sales")
            )
            .order_by("-total_sales")
        )
        return list(sales)

    @staticmethod
    def get_sales_by_region():
        """Get sales breakdown by region"""
        sales = (
            Sale.objects.values("region")
            .annotate(
                total_sales=Sum("sales"), count=Count("id"), avg_sales=Avg("sales")
            )
            .order_by("-total_sales")
        )
        return list(sales)

    @staticmethod
    def get_top_products(limit=10):
        """Get top performing products"""
        products = (
            Sale.objects.values("product_name")
            .annotate(
                total_sales=Sum("sales"), count=Count("id"), avg_sales=Avg("sales")
            )
            .order_by("-total_sales")[:limit]
        )
        return list(products)

    @staticmethod
    def get_product_performance():
        """Get comprehensive product performance metrics"""
        performance = (
            Sale.objects.values("product_name", "category")
            .annotate(
                total_sales=Sum("sales"),
                units_sold=Count("id"),
                avg_price=Avg("sales"),
                max_sale=Max("sales"),
                min_sale=Min("sales"),
            )
            .order_by("-total_sales")
        )
        return list(performance)

    @staticmethod
    def get_region_breakdown():
        """Get detailed region breakdown with metrics"""
        regions = (
            Sale.objects.values("region")
            .annotate(
                total_sales=Sum("sales"),
                num_transactions=Count("id"),
                avg_transaction=Avg("sales"),
                top_category=Count("category"),
                regions_covered=Count("region", distinct=True),
            )
            .order_by("-total_sales")
        )
        return list(regions)

    @staticmethod
    def get_category_breakdown():
        """Get detailed category breakdown"""
        categories = (
            Sale.objects.values("category")
            .annotate(
                total_sales=Sum("sales"),
                num_transactions=Count("id"),
                avg_transaction=Avg("sales"),
                num_products=Count("product_name", distinct=True),
                max_sale=Max("sales"),
            )
            .order_by("-total_sales")
        )
        return list(categories)

    @staticmethod
    def get_top_regions(limit=5):
        """Get top performing regions"""
        regions = (
            Sale.objects.values("region")
            .annotate(total_sales=Sum("sales"), count=Count("id"))
            .order_by("-total_sales")[:limit]
        )
        return list(regions)

    @staticmethod
    def get_sales_statistics():
        """Get comprehensive sales statistics"""
        return {
            "total_sales": AnalyticsService.get_total_sales(),
            "total_transactions": AnalyticsService.get_sales_count(),
            "average_sale": AnalyticsService.get_average_sale(),
            "max_sale": Sale.objects.aggregate(max=Max("sales"))["max"] or 0,
            "min_sale": Sale.objects.aggregate(min=Min("sales"))["min"] or 0,
        }

    @staticmethod
    def get_kpis():
        """Generate key performance indicators"""
        total_sales = AnalyticsService.get_total_sales()
        transactions = AnalyticsService.get_sales_count()
        avg_sale = AnalyticsService.get_average_sale()

        categories = Sale.objects.values("category").distinct().count()
        regions = Sale.objects.values("region").distinct().count()
        products = Sale.objects.values("product_name").distinct().count()

        top_category = (
            Sale.objects.values("category")
            .annotate(total=Sum("sales"))
            .order_by("-total")
            .first()
        )

        top_region = (
            Sale.objects.values("region")
            .annotate(total=Sum("sales"))
            .order_by("-total")
            .first()
        )

        return {
            "total_revenue": f"${total_sales:,.2f}",
            "total_transactions": transactions,
            "average_transaction": f"${avg_sale:.2f}",
            "categories": categories,
            "regions": regions,
            "products": products,
            "top_category": top_category["category"] if top_category else "N/A",
            "top_region": top_region["region"] if top_region else "N/A",
            "revenue_per_transaction": f"${avg_sale:.2f}",
        }

    @staticmethod
    def search_sales(query):
        """Search sales records by product name or region"""
        return (
            Sale.objects.filter(
                Q(product_name__icontains=query)
                | Q(region__icontains=query)
                | Q(category__icontains=query)
            )
            .values()
            .order_by("-sales")[:20]
        )

    @staticmethod
    def get_category_region_analysis():
        """Get analysis of categories by regions"""
        analysis = (
            Sale.objects.values("category", "region")
            .annotate(total_sales=Sum("sales"), count=Count("id"))
            .order_by("category", "-total_sales")
        )
        return list(analysis)

    @staticmethod
    def get_trend_analysis():
        """Analyze sales trends"""
        stats = AnalyticsService.get_sales_statistics()
        categories = AnalyticsService.get_sales_by_category()

        return {
            "statistics": stats,
            "top_categories": categories[:5],
            "total_unique_categories": len(categories),
        }

    @staticmethod
    def get_business_summary():
        """Generate executive business summary"""
        kpis = AnalyticsService.get_kpis()
        top_products = AnalyticsService.get_top_products(5)
        top_regions = AnalyticsService.get_top_regions(5)
        categories_data = AnalyticsService.get_sales_by_category()

        summary = {
            "executive_summary": {
                "period": "All Time",
                "total_revenue": kpis["total_revenue"],
                "transactions": kpis["total_transactions"],
                "avg_transaction_value": kpis["average_transaction"],
                "key_metric": f"Revenue per transaction: {kpis['revenue_per_transaction']}",
            },
            "top_performers": {
                "products": top_products,
                "regions": top_regions,
            },
            "market_distribution": {
                "categories": len(categories_data),
                "regions": kpis["regions"],
                "products": kpis["products"],
            },
        }
        return summary
