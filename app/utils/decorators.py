from functools import wraps
from flask import jsonify, request, abort
from flask_login import current_user
from app.repositories.room_repository import RoomRepository

def json_login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            return jsonify({'error': 'Authentication required', 'status': 401}), 401
        return f(*args, **kwargs)
    return decorated_function

def room_access_required(f):
    @wraps(f)
    def decorated_function(room_id, *args, **kwargs):
        if not current_user.is_authenticated:
            if request.path.startswith('/api/'):
                return jsonify({'error': 'Authentication required', 'status': 401}), 401
            abort(401)
        
        room = RoomRepository.get_by_id(room_id)
        if not room:
            if request.path.startswith('/api/'):
                return jsonify({'error': 'Room not found', 'status': 404}), 404
            abort(404)

        if room.is_private or room.room_type == 'private':
            if not RoomRepository.is_member(room_id, current_user.id):
                if request.path.startswith('/api/'):
                    return jsonify({'error': 'Room access denied. Membership required.', 'status': 403}), 403
                abort(403)

        return f(room_id, *args, **kwargs)
    return decorated_function
