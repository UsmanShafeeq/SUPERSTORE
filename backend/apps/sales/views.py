"""
Improved Sales API Views - Professional Backend Architecture
"""

import logging
from django.utils import timezone
from rest_framework.response import Response
from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.pagination import PageNumberPagination

from .models import Sale
from .serializers import SaleSerializer
from .services import SalesService
from config.utils.helpers import format_response, get_date_filter_params, log_api_call

logger = logging.getLogger(__name__)


class SalePagination(PageNumberPagination):
    """Custom pagination for sales list"""

    page_size = 20
    page_size_query_param = "page_size"
    max_page_size = 100


class SaleListAPIView(generics.ListAPIView):
    """
    List all sales with pagination, filtering, and search.

    Query parameters:
    - page: Page number (default: 1)
    - page_size: Items per page (default: 20)
    - search: Search by product name or customer name
    - category: Filter by category
    - region: Filter by region
    - segment: Filter by segment
    - ordering: Sort by field (prefix with - for descending)
    """

    queryset = Sale.objects.all().order_by("-id")
    serializer_class = SaleSerializer
    pagination_class = SalePagination
    filterset_fields = ["category", "region", "segment"]
    search_fields = ["product_name", "customer_name"]
    ordering_fields = ["id", "sales", "order_date"]
    ordering = ["-id"]

    def get_queryset(self):
        """Apply custom filters if provided"""
        queryset = super().get_queryset()

        # Get filter parameters from request
        search = self.request.query_params.get("search")
        category = self.request.query_params.get("category")
        region = self.request.query_params.get("region")
        segment = self.request.query_params.get("segment")

        # Apply filters using SalesService
        queryset = SalesService.filter_sales(
            search_query=search,
            category=category,
            region=region,
            segment=segment,
        )

        return queryset


class SaleDetailAPIView(generics.RetrieveAPIView):
    """Retrieve details of a specific sale."""

    queryset = Sale.objects.all()
    serializer_class = SaleSerializer
    lookup_field = "pk"


class DashboardAPIView(APIView):
    """
    Comprehensive dashboard API with KPIs, analytics, and insights.

    Query parameters:
    - filter: "all", "today", "week", "month", "year" (default: all)
    - start_date: Custom start date (YYYY-MM-DD)
    - end_date: Custom end date (YYYY-MM-DD)
    """

    def get(self, request):
        """Get dashboard data with comprehensive analytics"""
        try:
            # Get filter type
            filter_type = request.GET.get("filter", "all")
            start_date_str = request.GET.get("start_date")
            end_date_str = request.GET.get("end_date")

            # Parse custom dates if provided
            start_date = None
            end_date = None

            if start_date_str or end_date_str:
                try:
                    if start_date_str:
                        start_date = timezone.datetime.strptime(
                            start_date_str, "%Y-%m-%d"
                        ).date()
                    if end_date_str:
                        end_date = timezone.datetime.strptime(
                            end_date_str, "%Y-%m-%d"
                        ).date()
                except ValueError:
                    return Response(
                        format_response(
                            success=False,
                            error="Invalid date format. Use YYYY-MM-DD",
                            status_code=400,
                        ),
                        status=status.HTTP_400_BAD_REQUEST,
                    )
            else:
                # Use predefined filters
                date_params = get_date_filter_params(filter_type)
                start_date = date_params.get("start_date")
                end_date = date_params.get("end_date")

            # Get filtered queryset
            queryset = SalesService.filter_sales(
                start_date=start_date, end_date=end_date
            )

            # Get analytics data using SalesService
            kpi = SalesService.get_kpi(queryset, start_date, end_date)
            top_products = SalesService.get_top_products(queryset)
            category_sales = SalesService.get_sales_by_category(queryset)
            region_sales = SalesService.get_sales_by_region(queryset)
            monthly_sales = SalesService.get_monthly_sales(queryset)
            segment_sales = SalesService.get_sales_by_segment(queryset)
            forecast = SalesService.get_sales_forecast(queryset)
            insights = SalesService.get_sales_insights(queryset)

            dashboard_data = {
                "kpi": kpi,
                "top_products": top_products,
                "category_sales": category_sales,
                "region_sales": region_sales,
                "monthly_sales": monthly_sales,
                "segment_sales": segment_sales,
                "forecast": forecast,
                "insights": insights,
                "filter_applied": filter_type,
                "date_range": {
                    "start_date": start_date_str
                    or (str(start_date) if start_date else None),
                    "end_date": end_date_str or (str(end_date) if end_date else None),
                },
            }

            log_api_call("dashboard", "GET", status_code=200)

            return Response(
                format_response(
                    success=True,
                    message="Dashboard data retrieved successfully",
                    data=dashboard_data,
                    status_code=200,
                ),
                status=status.HTTP_200_OK,
            )

        except Exception as e:
            logger.error(f"Error in dashboard API: {str(e)}", exc_info=True)
            return Response(
                format_response(success=False, error=str(e), status_code=500),
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
