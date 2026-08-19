from app.websocket.handlers import (
    handle_connect,
    handle_disconnect,
    handle_join_room,
    handle_leave_room,
    handle_send_message,
    handle_send_dm,
    handle_status_change,
    handle_typing,
    handle_stop_typing,
    handle_add_reaction
)

def register_socket_events(socketio):
    socketio.on_event('connect', handle_connect)
    socketio.on_event('disconnect', handle_disconnect)
    socketio.on_event('join_room', handle_join_room)
    socketio.on_event('leave_room', handle_leave_room)
    socketio.on_event('send_message', handle_send_message)
    socketio.on_event('send_dm', handle_send_dm)
    socketio.on_event('status_change', handle_status_change)
    socketio.on_event('typing', handle_typing)
    socketio.on_event('stop_typing', handle_stop_typing)
    socketio.on_event('add_reaction', handle_add_reaction)

