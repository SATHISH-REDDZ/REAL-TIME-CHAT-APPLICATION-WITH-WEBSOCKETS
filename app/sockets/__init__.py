from app.sockets.connection import register_connection_events
from app.sockets.messaging import register_message_events
from app.sockets.rooms import register_room_events
from app.sockets.typing import register_typing_events
from app.sockets.reactions import register_reaction_events
from app.sockets.threads import register_thread_events
from app.sockets.notifications import register_notification_events

def register_all_sockets(socketio):
    register_connection_events(socketio)
    register_message_events(socketio)
    register_room_events(socketio)
    register_typing_events(socketio)
    register_reaction_events(socketio)
    register_thread_events(socketio)
    register_notification_events(socketio)
