from django.urls import path
from ai.websocket.consumers import ChatConsumer

# WebSocket URL patterns for AI app
websocket_urlpatterns = [
    path("ws/chat/", ChatConsumer.as_asgi()),
]
