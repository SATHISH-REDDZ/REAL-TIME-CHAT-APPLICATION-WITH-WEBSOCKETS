import pytest

def test_health_api(client):
    response = client.get('/api/health')
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data['status'] == 'success'
    assert json_data['websocket'] == 'enabled'

def test_get_rooms_api(client):
    # Register & Login
    client.post('/register', json={'username': 'chatuser1', 'email': 'chat1@example.com', 'password': 'password123'})
    client.post('/login', json={'email': 'chat1@example.com', 'password': 'password123'})

    response = client.get('/api/rooms')
    assert response.status_code == 200
    rooms = response.get_json()
    assert isinstance(rooms, list)

def test_create_room_api(client):
    # Register & Login
    client.post('/register', json={'username': 'chatuser2', 'email': 'chat2@example.com', 'password': 'password123'})
    client.post('/login', json={'email': 'chat2@example.com', 'password': 'password123'})

    response = client.post('/api/rooms', json={
        'name': 'developers',
        'description': 'Dev chat'
    })
    assert response.status_code == 201
    json_data = response.get_json()
    assert json_data['name'] == 'developers'

def test_chat_page(client):
    # Register & Login
    client.post('/register', json={'username': 'chatuser3', 'email': 'chat3@example.com', 'password': 'password123'})
    client.post('/login', json={'email': 'chat3@example.com', 'password': 'password123'})

    response = client.get('/chat')
    assert response.status_code == 200
    assert b"Real-Time Chat" in response.data
