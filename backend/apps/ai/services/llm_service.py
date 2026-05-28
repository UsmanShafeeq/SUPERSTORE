"""
Professional LLM Service for Nova AI Platform
Handles all interactions with the local Ollama LLM.
"""

import requests
import logging
from typing import List, Dict, Optional

logger = logging.getLogger(__name__)


class LLMServiceException(Exception):
    """Custom exception for LLM Service errors"""

    pass


class LLMService:
    """
    Service for interacting with Ollama LLM.
    Provides methods for chat, context building, and response handling.
    """

    # Configuration
    LLM_URL = "http://localhost:11434/api/generate"
    MODEL = "llama3"
    TEMPERATURE = 0.7
    MAX_CONTEXT_MESSAGES = 5
    TIMEOUT = 120

    @classmethod
    def check_health(cls) -> bool:
        """
        Check if LLM service is running and healthy.

        Returns:
            bool: True if LLM is available, False otherwise
        """
        try:
            response = requests.get("http://localhost:11434/api/tags", timeout=5)
            return response.status_code == 200
        except Exception as e:
            logger.warning(f"LLM health check failed: {str(e)}")
            return False

    @staticmethod
    def get_sales_context(limit: int = 20) -> List[Dict]:
        """
        Retrieve recent sales data for LLM context.

        Args:
            limit: Number of recent sales to retrieve

        Returns:
            List of sales data dictionaries
        """
        try:
            from apps.sales.models import Sale

            sales = (
                Sale.objects.all()
                .values(
                    "id", "product_name", "category", "region", "sales", "order_date"
                )
                .order_by("-order_date")[:limit]
            )
            return list(sales)
        except Exception as e:
            logger.error(f"Error retrieving sales context: {str(e)}")
            return []

    @staticmethod
    def build_conversation_history(history: List[Dict]) -> str:
        """
        Build formatted conversation history for prompt context.

        Args:
            history: List of previous messages

        Returns:
            Formatted history string
        """
        if not history:
            return ""

        formatted_history = ""
        # Keep last N messages for context
        recent_messages = history[-LLMService.MAX_CONTEXT_MESSAGES :]

        for msg in recent_messages:
            role = msg.get("role", "unknown").upper()
            text = msg.get("text", "")
            if text:
                formatted_history += f"\n{role}: {text}"

        return formatted_history

    @classmethod
    def build_system_prompt(cls, sales_context: List[Dict], history: str) -> str:
        """
        Build the system prompt for the LLM.

        Args:
            sales_context: Current sales data for context
            history: Conversation history

        Returns:
            Complete system prompt
        """
        # Format sales context for readability
        context_str = ""
        if sales_context:
            context_str = "RECENT SALES DATA:\n"
            for sale in sales_context[:10]:
                context_str += (
                    f"- {sale.get('product_name', 'N/A')} | "
                    f"Category: {sale.get('category', 'N/A')} | "
                    f"Region: {sale.get('region', 'N/A')} | "
                    f"Sales: ${sale.get('sales', 0):,.2f}\n"
                )
        else:
            context_str = "RECENT SALES DATA: No recent sales data available."

        prompt = f"""You are Nova, an advanced AI Business Analyst for the Superstore platform. 
You provide data-driven insights, analysis, and recommendations about sales performance.
You are professional, concise, and focused on actionable business insights.

{context_str}

CONVERSATION HISTORY:{history}

Provide helpful, accurate responses based on the available data."""

        return prompt

    @classmethod
    def ask_llm(
        cls,
        message: str,
        conversation_history: Optional[List[Dict]] = None,
        stream: bool = False,
    ) -> str:
        """
        Send a message to the LLM and get a response.

        Args:
            message: User's message
            conversation_history: Previous conversation messages
            stream: Whether to stream the response

        Returns:
            LLM response text

        Raises:
            LLMServiceException: If LLM is unavailable or returns an error
        """
        if not message or not message.strip():
            raise LLMServiceException("Message cannot be empty")

        try:
            # Get sales context and build prompt
            sales_context = cls.get_sales_context()
            history_str = cls.build_conversation_history(conversation_history or [])
            system_prompt = cls.build_system_prompt(sales_context, history_str)

            # Prepare full prompt with user message
            full_prompt = f"{system_prompt}\n\nUSER: {message}\n\nASSISTANT:"

            # Send request to LLM
            response = requests.post(
                cls.LLM_URL,
                json={
                    "model": cls.MODEL,
                    "prompt": full_prompt,
                    "stream": stream,
                    "temperature": cls.TEMPERATURE,
                },
                timeout=cls.TIMEOUT,
            )

            if response.status_code != 200:
                raise LLMServiceException(
                    f"LLM returned status code {response.status_code}"
                )

            response_text = response.json().get("response", "").strip()

            if not response_text:
                raise LLMServiceException("Empty response from LLM")

            logger.info(
                f"LLM response generated successfully for message: {message[:50]}"
            )
            return response_text

        except requests.exceptions.ConnectionError as e:
            logger.error(f"Failed to connect to LLM: {str(e)}")
            raise LLMServiceException(
                "Cannot connect to LLM service. Is Ollama running on localhost:11434?"
            )
        except requests.exceptions.Timeout:
            logger.error("LLM request timed out")
            raise LLMServiceException("LLM response timeout. Please try again.")
        except Exception as e:
            logger.error(f"Unexpected error in LLM service: {str(e)}")
            raise LLMServiceException(f"LLM Error: {str(e)}")

    @classmethod
    def stream_response(
        cls, message: str, conversation_history: Optional[List[Dict]] = None
    ):
        """
        Stream response from LLM token by token.
        Useful for real-time chat interfaces.

        Args:
            message: User's message
            conversation_history: Previous conversation messages

        Yields:
            Response tokens

        Raises:
            LLMServiceException: If LLM is unavailable
        """
        if not message or not message.strip():
            raise LLMServiceException("Message cannot be empty")

        try:
            sales_context = cls.get_sales_context()
            history_str = cls.build_conversation_history(conversation_history or [])
            system_prompt = cls.build_system_prompt(sales_context, history_str)
            full_prompt = f"{system_prompt}\n\nUSER: {message}\n\nASSISTANT:"

            response = requests.post(
                cls.LLM_URL,
                json={
                    "model": cls.MODEL,
                    "prompt": full_prompt,
                    "stream": True,
                    "temperature": cls.TEMPERATURE,
                },
                stream=True,
                timeout=cls.TIMEOUT,
            )

            if response.status_code != 200:
                raise LLMServiceException(f"LLM error: {response.status_code}")

            for line in response.iter_lines():
                if line:
                    try:
                        data = response.json() if isinstance(line, dict) else None
                        if data:
                            token = data.get("response", "")
                            if token:
                                yield token
                    except Exception:
                        continue

        except Exception as e:
            logger.error(f"Error streaming LLM response: {str(e)}")
            raise LLMServiceException(f"Streaming error: {str(e)}")
