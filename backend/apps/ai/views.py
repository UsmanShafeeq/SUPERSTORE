"""
Professional AI Chat & Health Check APIs
"""

import logging
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from apps.ai.services import LLMService, LLMServiceException
from config.utils.helpers import format_response, log_api_call

logger = logging.getLogger(__name__)


class ChatAPIView(APIView):
    """
    Professional Chat API endpoint for interacting with the AI assistant.

    Accepts POST requests with:
    - message: User's message (required)
    - history: Previous conversation messages (optional)
    - stream: Whether to stream response (optional, default: false)

    Returns:
    - response: AI assistant's response
    - status: success or error
    - message_id: Unique identifier for the response
    """

    def post(self, request):
        """Handle chat message"""
        try:
            message = request.data.get("message", "").strip()
            conversation_history = request.data.get("history", [])
            stream = request.data.get("stream", False)

            if not message:
                return Response(
                    format_response(
                        success=False, error="Message cannot be empty", status_code=400
                    ),
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # Get LLM response
            response_text = LLMService.ask_llm(
                message, conversation_history, stream=stream
            )

            log_api_call("chat", "POST", status_code=200)

            return Response(
                format_response(
                    success=True,
                    message="Response generated successfully",
                    data={
                        "response": response_text,
                        "message": message,
                    },
                    status_code=200,
                ),
                status=status.HTTP_200_OK,
            )

        except LLMServiceException as e:
            logger.warning(f"LLM Service error: {str(e)}")
            return Response(
                format_response(success=False, error=str(e), status_code=503),
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )

        except Exception as e:
            logger.error(f"Unexpected error in chat API: {str(e)}", exc_info=True)
            return Response(
                format_response(
                    success=False,
                    error="An error occurred while processing your message",
                    status_code=500,
                ),
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class HealthCheckView(APIView):
    """
    Health check endpoint for monitoring LLM service availability.

    Returns:
    - status: healthy or unavailable
    - llm_available: boolean indicating LLM availability
    - message: descriptive message
    """

    def get(self, request):
        """Check LLM service health"""
        try:
            # Check if LLM service is available
            try:
                is_healthy = LLMService.check_health()
            except Exception as check_error:
                logger.warning(f"LLM health check failed: {str(check_error)}")
                is_healthy = False

            # Return response with health status
            response_data = {
                "status": "success",
                "llm_available": is_healthy,
                "service": "Ollama LLM",
            }

            if not is_healthy:
                response_data["hint"] = "Make sure Ollama is running with: ollama serve"

            return Response(response_data, status=status.HTTP_200_OK)

        except Exception as e:
            logger.error(f"Error in health check endpoint: {str(e)}", exc_info=True)
            return Response(
                {
                    "status": "error",
                    "llm_available": False,
                    "error": "Unable to check health status",
                },
                status=status.HTTP_200_OK,
            )
