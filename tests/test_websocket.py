import pytest
from app.extensions import socketio

def test_websocket_connection_and_events(app, client):
    # Register & Login
    client.post('/register', json={'username': 'wsuser', 'email': 'wsuser@example.com', 'password': 'password123'})
    client.post('/login', json={'email': 'wsuser@example.com', 'password': 'password123'})

    # Connect SocketIO test client with authenticated flask test client session
    socket_client = socketio.test_client(app, flask_test_client=client)
    assert socket_client.is_connected()

    # Emit join_room
    socket_client.emit('join_room', {'room_id': 1})
    received = socket_client.get_received()
    assert isinstance(received, list)

    socket_client.disconnect()
