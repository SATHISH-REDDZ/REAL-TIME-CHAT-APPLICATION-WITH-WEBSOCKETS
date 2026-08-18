import os
from flask import Flask, request, jsonify, redirect, url_for
from config import Config
from app.extensions import db, login_manager, socketio
from app.models import User
from app.errors import register_error_handlers
from app.middleware import setup_middleware

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))

@login_manager.unauthorized_handler
def unauthorized():
    if request.path.startswith('/api/') or request.is_json or request.accept_mimetypes.best == 'application/json':
        return jsonify({'error': 'Authentication required', 'status': 401}), 401
    return redirect(url_for('auth.login', next=request.url))

def create_app(config_class=Config):
    app = Flask(
        __name__,
        template_folder=os.path.join(os.path.dirname(os.path.dirname(__file__)), 'templates'),
        static_folder=os.path.join(os.path.dirname(os.path.dirname(__file__)), 'static')
    )
    
    app.config.from_object(config_class)

    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    socketio.init_app(app, cors_allowed_origins="*")

    # Setup Middleware
    setup_middleware(app)

    # Register blueprints
    from app.routes import auth_bp, user_bp, room_bp, message_bp, notification_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(room_bp)
    app.register_blueprint(message_bp)
    app.register_blueprint(notification_bp)

    # Register socket events
    from app.websocket import register_socket_events
    register_socket_events(socketio)

    # Register error handlers
    register_error_handlers(app)

    # Create tables automatically within app context
    with app.app_context():
        os.makedirs(app.instance_path, exist_ok=True)
        db.create_all()

    return app
