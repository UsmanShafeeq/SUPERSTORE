import os

from channels.routing import ProtocolTypeRouter, URLRouter
from django.core.asgi import get_asgi_application

from apps.ai.routing import websocket_urlpatterns as ai_websocket_urlpatterns
from apps.sales.routing import websocket_urlpatterns as sales_websocket_urlpatterns

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

django_asgi_app = get_asgi_application()

# Merge all WebSocket URL patterns from different apps
all_websocket_patterns = ai_websocket_urlpatterns + sales_websocket_urlpatterns

application = ProtocolTypeRouter(
    {
        "http": django_asgi_app,
        "websocket": URLRouter(all_websocket_patterns),
    }
)
