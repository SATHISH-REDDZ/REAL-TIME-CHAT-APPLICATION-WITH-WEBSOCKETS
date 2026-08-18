import pytest

def test_send_and_get_messages(client):
    # Register & Login User A
    client.post('/register', json={'username': 'sender', 'email': 'sender@example.com', 'password': 'password123'})
    client.post('/login', json={'email': 'sender@example.com', 'password': 'password123'})

    # Get General Room (seeded room_id 1)
    res_rooms = client.get('/api/rooms')
    assert res_rooms.status_code == 200
    room_id = res_rooms.json[0]['id']

    # Send Room Message
    res_send = client.post('/api/messages', json={
        'room_id': room_id,
        'content': 'Hello from test suite!'
    })
    assert res_send.status_code == 201
    assert res_send.json['content'] == 'Hello from test suite!'

    # Retrieve Messages
    res_get = client.get(f'/api/messages/{room_id}')
    assert res_get.status_code == 200
    assert len(res_get.json) >= 1
