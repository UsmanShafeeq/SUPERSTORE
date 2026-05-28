"""
Report Generator - Create professional business reports
"""

from datetime import datetime
from apps.ai.services.analytics_service import AnalyticsService
import json


class ReportGenerator:
    """Generate professional business reports in various formats"""

    @staticmethod
    def generate_summary_report():
        """Generate executive summary report"""
        business_summary = AnalyticsService.get_business_summary()
        kpis = AnalyticsService.get_kpis()

        report = {
            "report_type": "Executive Summary",
            "generated_at": datetime.now().isoformat(),
            "period": "All Time",
            "kpis": kpis,
            "executive_summary": business_summary["executive_summary"],
            "highlights": {
                "top_product": (
                    business_summary["top_performers"]["products"][0]["product_name"]
                    if business_summary["top_performers"]["products"]
                    else "N/A"
                ),
                "top_region": (
                    business_summary["top_performers"]["regions"][0]["region"]
                    if business_summary["top_performers"]["regions"]
                    else "N/A"
                ),
                "total_categories": business_summary["market_distribution"][
                    "categories"
                ],
            },
        }
        return report

    @staticmethod
    def generate_sales_report():
        """Generate detailed sales report"""
        stats = AnalyticsService.get_sales_statistics()
        by_category = AnalyticsService.get_sales_by_category()
        by_region = AnalyticsService.get_sales_by_region()

        report = {
            "report_type": "Sales Report",
            "generated_at": datetime.now().isoformat(),
            "sales_statistics": stats,
            "sales_by_category": by_category,
            "sales_by_region": by_region,
            "total_categories": len(by_category),
            "total_regions": len(by_region),
        }
        return report

    @staticmethod
    def generate_region_report(region=None):
        """Generate region-specific report"""
        if region:
            region_data = AnalyticsService.search_sales(region)
        else:
            region_data = AnalyticsService.get_sales_by_region()

        breakdown = AnalyticsService.get_region_breakdown()

        report = {
            "report_type": "Region Report",
            "generated_at": datetime.now().isoformat(),
            "region": region or "All Regions",
            "region_breakdown": breakdown,
            "data_points": len(region_data) if isinstance(region_data, list) else 1,
        }
        return report

    @staticmethod
    def generate_product_report():
        """Generate product performance report"""
        performance = AnalyticsService.get_product_performance()
        top_products = AnalyticsService.get_top_products(10)

        total_sales = sum(p["total_sales"] for p in performance)

        products_with_share = []
        for prod in performance:
            share = (prod["total_sales"] / total_sales * 100) if total_sales > 0 else 0
            prod["market_share"] = round(share, 2)
            products_with_share.append(prod)

        report = {
            "report_type": "Product Performance Report",
            "generated_at": datetime.now().isoformat(),
            "total_products": len(performance),
            "total_sales": total_sales,
            "top_performers": top_products,
            "all_products": products_with_share,
        }
        return report

    @staticmethod
    def generate_forecast_report():
        """Generate forecast and trend report"""
        stats = AnalyticsService.get_sales_statistics()
        categories = AnalyticsService.get_sales_by_category()
        regions = AnalyticsService.get_sales_by_region()

        # Simple trend indicators
        avg_sale = stats["average_sale"]
        total_sales = stats["total_sales"]
        num_transactions = stats.get(
            "num_transactions", AnalyticsService.get_sales_count()
        )

        report = {
            "report_type": "Forecast Report",
            "generated_at": datetime.now().isoformat(),
            "current_metrics": {
                "total_sales": total_sales,
                "avg_transaction": avg_sale,
                "total_transactions": num_transactions,
            },
            "growth_indicators": {
                "top_growing_category": (
                    categories[0]["category"] if categories else "N/A"
                ),
                "top_region_performance": regions[0]["region"] if regions else "N/A",
            },
            "recommendations": [
                "Focus marketing on top performing categories",
                "Expand in high-performing regions",
                "Optimize inventory for top products",
                "Improve sales in underperforming categories",
            ],
        }
        return report

    @staticmethod
    def generate_category_report():
        """Generate category analysis report"""
        breakdown = AnalyticsService.get_category_breakdown()
        by_category = AnalyticsService.get_sales_by_category()

        report = {
            "report_type": "Category Analysis Report",
            "generated_at": datetime.now().isoformat(),
            "categories": breakdown,
            "total_categories": len(breakdown),
            "summary": by_category,
        }
        return report

    @staticmethod
    def generate_report(report_type="summary"):
        """Generate report by type"""
        generators = {
            "summary": ReportGenerator.generate_summary_report,
            "sales": ReportGenerator.generate_sales_report,
            "region": ReportGenerator.generate_region_report,
            "product": ReportGenerator.generate_product_report,
            "forecast": ReportGenerator.generate_forecast_report,
            "category": ReportGenerator.generate_category_report,
        }

        generator = generators.get(
            report_type.lower(), ReportGenerator.generate_summary_report
        )
        return generator()

    @staticmethod
    def format_report_as_text(report):
        """Format report as readable text"""
        text = f"\n{'='*60}\n"
        text += f"{report.get('report_type', 'Report').upper()}\n"
        text += f"Generated: {report.get('generated_at', 'N/A')}\n"
        text += f"{'='*60}\n\n"

        for key, value in report.items():
            if key not in ["report_type", "generated_at"]:
                text += f"## {key.replace('_', ' ').title()}\n"
                if isinstance(value, dict):
                    for k, v in value.items():
                        text += f"  {k}: {v}\n"
                elif isinstance(value, list):
                    for item in value:
                        text += f"  - {item}\n"
                else:
                    text += f"  {value}\n"
                text += "\n"

        return text

    @staticmethod
    def get_available_reports():
        """List available report types"""
        return [
            "summary",
            "sales",
            "region",
            "product",
            "forecast",
            "category",
        ]
