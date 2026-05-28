"""
WebSocket Consumer - Real-time streaming chat with async support
"""

import json
import asyncio
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from asgiref.sync import sync_to_async


class ChatConsumer(AsyncWebsocketConsumer):
    """WebSocket consumer for real-time streaming chat"""

    async def connect(self):
        """Handle WebSocket connection"""
        self.room_name = "chat"
        self.room_group_name = f"chat_group"

        # Join room group
        await self.channel_layer.group_add(self.room_group_name, self.channel_name)

        await self.accept()
        await self.send(
            json.dumps(
                {
                    "type": "connection",
                    "message": "Connected to chat server",
                    "status": "connected",
                }
            )
        )

    async def disconnect(self, close_code):
        """Handle WebSocket disconnection"""
        await self.channel_layer.group_discard(self.room_group_name, self.channel_name)

    async def receive(self, text_data):
        """Handle incoming WebSocket message"""
        try:
            data = json.loads(text_data)
            message = data.get("message", "")
            conversation_history = data.get("history", [])

            if not message:
                await self.send(
                    json.dumps(
                        {"type": "error", "message": "Empty message", "status": "error"}
                    )
                )
                return

            # Stream the response
            await self.stream_llm_response(message, conversation_history)

        except json.JSONDecodeError:
            await self.send(
                json.dumps(
                    {"type": "error", "message": "Invalid JSON", "status": "error"}
                )
            )
        except Exception as e:
            await self.send(
                json.dumps({"type": "error", "message": str(e), "status": "error"})
            )

    async def stream_llm_response(self, message, conversation_history):
        """Stream LLM response token by token"""
        try:
            # Use sync_to_async to call blocking LLM service
            from ai.llm_service import EnhancedLLMService

            # Send streaming start notification
            await self.send(json.dumps({"type": "stream_start", "status": "streaming"}))

            # Get the streaming generator from LLM
            generator = await sync_to_async(EnhancedLLMService.ask_llm_streaming)(
                message, conversation_history
            )

            # Stream each token
            async for token in sync_to_async(lambda: generator)():
                await self.send(
                    json.dumps(
                        {"type": "stream", "token": token, "status": "streaming"}
                    )
                )

                # Add small delay to prevent overwhelming the client
                await asyncio.sleep(0.01)

            # Send stream complete notification
            await self.send(json.dumps({"type": "stream_end", "status": "complete"}))

        except Exception as e:
            await self.send(
                json.dumps(
                    {
                        "type": "error",
                        "message": f"Streaming error: {str(e)}",
                        "status": "error",
                    }
                )
            )

    async def chat_message(self, event):
        """Handle chat messages from group"""
        message = event["message"]

        await self.send(
            json.dumps({"type": "chat", "message": message, "status": "received"})
        )
