from app.routes.auth_routes import auth_bp
from app.routes.user_routes import user_bp
from app.routes.room_routes import room_bp
from app.routes.message_routes import message_bp
from app.routes.notification_routes import notification_bp

__all__ = [
    'auth_bp',
    'user_bp',
    'room_bp',
    'message_bp',
    'notification_bp'
]
