"""
Security and Error Handling Middleware
"""

import logging
import json
from django.utils.deprecation import MiddlewareMixin
from django.http import JsonResponse
from django.core.exceptions import ValidationError

logger = logging.getLogger(__name__)


class SecurityHeadersMiddleware(MiddlewareMixin):
    """
    Add security headers to all responses.
    """

    def process_response(self, request, response):
        """Add security headers"""
        # Prevent clickjacking
        response["X-Frame-Options"] = "DENY"

        # Prevent MIME type sniffing
        response["X-Content-Type-Options"] = "nosniff"

        # Enable XSS protection
        response["X-XSS-Protection"] = "1; mode=block"

        # Strict Transport Security (HTTPS only)
        # Uncomment in production
        # response["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"

        return response


class ErrorHandlingMiddleware(MiddlewareMixin):
    """
    Global error handling middleware for API responses.
    """

    def process_exception(self, request, exception):
        """Handle exceptions and return JSON error responses"""

        # Log the error
        logger.error(
            f"Error: {type(exception).__name__} - {str(exception)}",
            exc_info=True,
            extra={
                "path": request.path,
                "method": request.method,
                "user": str(request.user),
            },
        )

        # Return appropriate error response
        if isinstance(exception, ValidationError):
            return JsonResponse(
                {
                    "status": "error",
                    "message": "Validation error",
                    "details": (
                        exception.message
                        if hasattr(exception, "message")
                        else str(exception)
                    ),
                },
                status=400,
            )

        # Generic error response
        return JsonResponse(
            {
                "status": "error",
                "message": "An error occurred while processing your request",
                "error_type": type(exception).__name__,
            },
            status=500,
        )


class RequestLoggingMiddleware(MiddlewareMixin):
    """
    Log all API requests for monitoring and debugging.
    """

    EXCLUDED_PATHS = ["/health/", "/static/", "/admin/"]

    def should_log(self, path):
        """Check if path should be logged"""
        return not any(path.startswith(p) for p in self.EXCLUDED_PATHS)

    def process_request(self, request):
        """Log incoming request"""
        if self.should_log(request.path):
            logger.info(
                f"{request.method} {request.path}",
                extra={
                    "user": str(request.user),
                    "ip": self.get_client_ip(request),
                },
            )

    def process_response(self, request, response):
        """Log response status"""
        if self.should_log(request.path):
            logger.info(
                f"Response: {response.status_code} for {request.path}",
                extra={"method": request.method},
            )
        return response

    @staticmethod
    def get_client_ip(request):
        """Get client IP from request"""
        x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
        if x_forwarded_for:
            ip = x_forwarded_for.split(",")[0]
        else:
            ip = request.META.get("REMOTE_ADDR")
        return ip
