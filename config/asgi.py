import os

import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup(set_prefix=False)

# Import handlers to ensure they are registered (must be after django.setup())
import alerts.liveview_components.alerts  # noqa: E402, F401
from channels.auth import AuthMiddlewareStack  # noqa: E402
from channels.routing import URLRouter  # noqa: E402
from django.urls import path  # noqa: E402
from django_asgi_realtime.asgi import get_asgi_application  # noqa: E402
from djust.websocket import LiveViewConsumer as DjustLiveViewConsumer  # noqa: E402
from reactor.urls import websocket_urlpatterns as reactor_ws_patterns  # noqa: E402

# Django LiveView is served by django-asgi-realtime (liveview_path() in
# config/urls.py); djust and Reactor still need Channels
application = get_asgi_application(
    websocket_fallback=AuthMiddlewareStack(
        URLRouter([
            path('ws/live/', DjustLiveViewConsumer.as_asgi()),
        ] + reactor_ws_patterns)
    ),
)
