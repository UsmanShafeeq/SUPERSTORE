"""
AI API Views - Chat, Reports, Analytics
Production Ready Version
"""

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from ai.llm_service import EnhancedLLMService
from apps.ai.services.analytics_service import AnalyticsService
from apps.ai.reports.report_generator import ReportGenerator


# =========================================================
# CHAT API
# =========================================================
class ChatAPIView(APIView):
    """
    Professional AI Chat API
    """

    def post(self, request):

        try:

            # ================= GET DATA =================
            message = request.data.get("message", "").strip()

            conversation_history = request.data.get("history", [])

            stream = request.data.get("stream", False)

            # ================= VALIDATION =================
            if not message:

                return Response(
                    {
                        "status": "error",
                        "message": "Message is required",
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # ================= SMART ROUTER =================
            agent = EnhancedLLMService.analyze_query(message)

            # ================= REPORT REQUEST =================
            if agent == "report_agent":

                report = ReportGenerator.generate_report("summary")

                report_text = ReportGenerator.format_report_as_text(report)

                return Response(
                    {
                        "status": "success",
                        "response_type": "report",
                        "agent": agent,
                        "response": report_text,
                    },
                    status=status.HTTP_200_OK,
                )

            # ================= NORMAL CHAT =================
            response = EnhancedLLMService.ask_llm(
                message,
                conversation_history,
            )

            return Response(
                {
                    "status": "success",
                    "response_type": "chat",
                    "agent": agent,
                    "response": response,
                },
                status=status.HTTP_200_OK,
            )

        except Exception as e:

            return Response(
                {
                    "status": "error",
                    "error_type": type(e).__name__,
                    "message": str(e),
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


# =========================================================
# REPORT API
# =========================================================
class ReportAPIView(APIView):
    """
    Generate professional business reports
    """

    def post(self, request):

        try:

            report_type = request.data.get("report_type", "summary").lower()

            available_reports = ReportGenerator.get_available_reports()

            # ================= VALIDATION =================
            if report_type not in available_reports:

                return Response(
                    {
                        "status": "error",
                        "message": (
                            f"Invalid report type. "
                            f"Available: {', '.join(available_reports)}"
                        ),
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # ================= GENERATE REPORT =================
            report = ReportGenerator.generate_report(report_type)

            report_text = ReportGenerator.format_report_as_text(report)

            return Response(
                {
                    "status": "success",
                    "report_type": report_type,
                    "report": report,
                    "report_text": report_text,
                },
                status=status.HTTP_200_OK,
            )

        except Exception as e:

            return Response(
                {
                    "status": "error",
                    "error_type": type(e).__name__,
                    "message": str(e),
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    # =====================================================
    # GET AVAILABLE REPORTS
    # =====================================================
    def get(self, request):

        try:

            reports = ReportGenerator.get_available_reports()

            return Response(
                {
                    "status": "success",
                    "available_reports": reports,
                },
                status=status.HTTP_200_OK,
            )

        except Exception as e:

            return Response(
                {
                    "status": "error",
                    "message": str(e),
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


# =========================================================
# ANALYTICS API
# =========================================================
class AnalyticsAPIView(APIView):
    """
    Real-time analytics endpoints
    """

    def get(self, request):

        try:

            endpoint = request.query_params.get("endpoint", "kpis")

            analytics_methods = {
                "kpis": AnalyticsService.get_kpis,
                "summary": AnalyticsService.get_business_summary,
                "statistics": AnalyticsService.get_sales_statistics,
                "categories": AnalyticsService.get_sales_by_category,
                "regions": AnalyticsService.get_sales_by_region,
                "products": AnalyticsService.get_top_products,
                "trends": AnalyticsService.get_trend_analysis,
            }

            # ================= VALIDATION =================
            if endpoint not in analytics_methods:

                return Response(
                    {
                        "status": "error",
                        "message": (
                            f"Invalid endpoint. "
                            f"Available: "
                            f"{', '.join(analytics_methods.keys())}"
                        ),
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # ================= EXECUTE METHOD =================
            data = analytics_methods[endpoint]()

            return Response(
                {
                    "status": "success",
                    "endpoint": endpoint,
                    "data": data,
                },
                status=status.HTTP_200_OK,
            )

        except Exception as e:

            return Response(
                {
                    "status": "error",
                    "error_type": type(e).__name__,
                    "message": str(e),
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


# =========================================================
# SEARCH API
# =========================================================
class SearchAPIView(APIView):
    """
    Search sales/business data
    """

    def post(self, request):

        try:

            query = request.data.get("query", "").strip()

            # ================= VALIDATION =================
            if not query:

                return Response(
                    {
                        "status": "error",
                        "message": "Query is required",
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # ================= SEARCH =================
            results = AnalyticsService.search_sales(query)

            return Response(
                {
                    "status": "success",
                    "query": query,
                    "count": len(results),
                    "results": results,
                },
                status=status.HTTP_200_OK,
            )

        except Exception as e:

            return Response(
                {
                    "status": "error",
                    "error_type": type(e).__name__,
                    "message": str(e),
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


# =========================================================
# HEALTH CHECK API
# =========================================================
class HealthCheckView(APIView):
    """
    AI System Health Check
    """

    def get(self, request):

        try:

            health = EnhancedLLMService.get_health_check()

            status_code = (
                status.HTTP_200_OK
                if health.get("status") == "healthy"
                else status.HTTP_503_SERVICE_UNAVAILABLE
            )

            return Response(
                {
                    "status": health.get("status"),
                    "llm": health.get("llm"),
                    "model": health.get("model"),
                    "vector_db": health.get("vector_db", "unknown"),
                    "database": health.get("database", "unknown"),
                },
                status=status_code,
            )

        except Exception as e:

            return Response(
                {
                    "status": "error",
                    "error_type": type(e).__name__,
                    "message": str(e),
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
