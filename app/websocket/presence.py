from datetime import datetime
from app.services.presence_service import PresenceService

# Active socket mappings: socket_id -> user_id, user_id -> set of socket_ids
active_connections = {}  # sid -> user_id
user_sockets = {}        # user_id -> set(sid)

def register_connection(sid, user_id):
    active_connections[sid] = user_id
    if user_id not in user_sockets:
        user_sockets[user_id] = set()
    user_sockets[user_id].add(sid)
    PresenceService.set_user_online(user_id)

def remove_connection(sid):
    if sid in active_connections:
        user_id = active_connections.pop(sid)
        if user_id in user_sockets:
            user_sockets[user_id].discard(sid)
            if not user_sockets[user_id]:
                del user_sockets[user_id]
                PresenceService.set_user_offline(user_id)
        return user_id
    return None

def get_user_sockets(user_id):
    return user_sockets.get(user_id, set())

def is_user_connected(user_id):
    return user_id in user_sockets and len(user_sockets[user_id]) > 0
