import os

from django.core.asgi import get_asgi_application

# 🔥 OPTIONAL (for WebSockets support later)
try:
    from channels.routing import ProtocolTypeRouter
except ImportError:
    ProtocolTypeRouter = None

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hospital_project.settings')

# Default Django ASGI app
django_asgi_app = get_asgi_application()


# =========================
# BASIC (No Channels)
# =========================
if ProtocolTypeRouter is None:
    application = django_asgi_app


# =========================
# ADVANCED (With Channels)
# =========================
else:
    from channels.auth import AuthMiddlewareStack
    from channels.routing import URLRouter
    import hospital_app.routing  # (you will create later)

    application = ProtocolTypeRouter({
        "http": django_asgi_app,

        # 🔥 WebSocket support
        "websocket": AuthMiddlewareStack(
            URLRouter(
                hospital_app.routing.websocket_urlpatterns
            )
        ),
    })