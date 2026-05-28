"""
Common utility functions for the API
"""

import logging
from typing import Any, Dict, Optional

logger = logging.getLogger(__name__)


def format_response(
    success: bool = True,
    message: str = "",
    data: Optional[Any] = None,
    error: Optional[str] = None,
    status_code: int = 200,
) -> Dict[str, Any]:
    """
    Format a standardized API response.

    Args:
        success: Whether the operation was successful
        message: Human-readable message
        data: Response data
        error: Error message if unsuccessful
        status_code: HTTP status code

    Returns:
        Dictionary with formatted response
    """
    response = {
        "status": "success" if success else "error",
        "message": message,
        "code": status_code,
    }

    if data is not None:
        response["data"] = data

    if error:
        response["error"] = error

    return response


def paginate_queryset(queryset, page: int = 1, page_size: int = 20):
    """
    Paginate a queryset.

    Args:
        queryset: Django queryset
        page: Page number (1-indexed)
        page_size: Items per page

    Returns:
        Tuple of (paginated_results, total_count, total_pages)
    """
    total_count = queryset.count()
    total_pages = (total_count + page_size - 1) // page_size

    start = (page - 1) * page_size
    end = start + page_size

    results = queryset[start:end]

    return list(results), total_count, total_pages


def get_date_filter_params(filter_type: str) -> Dict[str, Any]:
    """
    Get date range filter parameters based on filter type.

    Args:
        filter_type: "today", "week", "month", "year", or "all"

    Returns:
        Dictionary with start_date and end_date
    """
    from django.utils import timezone
    from datetime import timedelta

    today = timezone.now().date()

    filters = {
        "today": {
            "start_date": today,
            "end_date": today,
        },
        "week": {
            "start_date": today - timedelta(days=today.weekday()),
            "end_date": today,
        },
        "month": {
            "start_date": today.replace(day=1),
            "end_date": today,
        },
        "year": {
            "start_date": today.replace(month=1, day=1),
            "end_date": today,
        },
        "all": {
            "start_date": None,
            "end_date": None,
        },
    }

    return filters.get(filter_type, filters["all"])


def log_api_call(
    endpoint: str,
    method: str,
    user: Optional[str] = None,
    status_code: int = 200,
    duration_ms: float = 0,
):
    """
    Log an API call for monitoring.

    Args:
        endpoint: API endpoint path
        method: HTTP method
        user: User making the request
        status_code: Response status code
        duration_ms: Request duration in milliseconds
    """
    logger.info(
        f"{method} {endpoint} - {status_code}",
        extra={
            "endpoint": endpoint,
            "method": method,
            "user": user,
            "status_code": status_code,
            "duration_ms": duration_ms,
        },
    )
