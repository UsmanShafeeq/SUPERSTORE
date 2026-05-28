"""
WebSocket Consumer for Real-time Chat
Handles streaming responses from LLM.
"""

import json
import logging
from channels.generic.websocket import AsyncWebsocketConsumer
from .services import LLMService, LLMServiceException

logger = logging.getLogger(__name__)


class ChatConsumer(AsyncWebsocketConsumer):
    """
    WebSocket consumer for real-time streaming chat.
    Handles bidirectional communication with the chat client.
    """

    async def connect(self):
        """Handle WebSocket connection"""
        await self.accept()
        logger.info("WebSocket connection established")

        # Send connection confirmation
        await self.send(
            text_data=json.dumps(
                {
                    "type": "system",
                    "message": "Connected to Nova AI Assistant",
                    "status": "connected",
                }
            )
        )

    async def disconnect(self, close_code):
        """Handle WebSocket disconnection"""
        logger.info(f"WebSocket disconnected with code: {close_code}")

    async def receive(self, text_data):
        """Handle incoming WebSocket message"""
        try:
            # Parse incoming message
            data = json.loads(text_data)
            message = data.get("message", "").strip()
            history = data.get("history", [])

            if not message:
                await self.send(
                    text_data=json.dumps(
                        {
                            "type": "error",
                            "message": "Message cannot be empty",
                            "status": "error",
                        }
                    )
                )
                return

            logger.info(f"Received message: {message[:50]}")

            try:
                # Get response from LLM
                response = LLMService.ask_llm(message, history)

                # Send response back to client
                await self.send(
                    text_data=json.dumps(
                        {"type": "response", "message": response, "status": "success"}
                    )
                )

                logger.info("Response sent successfully")

            except LLMServiceException as e:
                logger.warning(f"LLM Service error: {str(e)}")
                await self.send(
                    text_data=json.dumps(
                        {"type": "error", "message": str(e), "status": "llm_error"}
                    )
                )

        except json.JSONDecodeError:
            logger.error("Invalid JSON in WebSocket message")
            await self.send(
                text_data=json.dumps(
                    {
                        "type": "error",
                        "message": "Invalid message format",
                        "status": "error",
                    }
                )
            )

        except Exception as e:
            logger.error(f"Unexpected error in chat consumer: {str(e)}", exc_info=True)
            await self.send(
                text_data=json.dumps(
                    {
                        "type": "error",
                        "message": "An error occurred while processing your message",
                        "status": "error",
                    }
                )
            )
