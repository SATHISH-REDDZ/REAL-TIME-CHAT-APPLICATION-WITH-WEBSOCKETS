import pytest

def test_create_and_join_room(client):
    # Register & Login User 1
    client.post('/register', json={
        'username': 'roomowner',
        'email': 'roomowner@example.com',
        'password': 'password123'
    })
    client.post('/login', json={
        'email': 'roomowner@example.com',
        'password': 'password123'
    })

    # Create Public Room
    res = client.post('/api/rooms', json={
        'name': 'DevTalk',
        'description': 'Software development room',
        'room_type': 'public'
    })
    assert res.status_code == 201
    room_id = res.json['id']

    # Get room details
    res_get = client.get(f'/api/rooms/{room_id}')
    assert res_get.status_code == 200
    assert res_get.json['name'] == 'DevTalk'

def test_private_room_authorization(client):
    # Register User A (owner)
    client.post('/register', json={'username': 'userA', 'email': 'usera@example.com', 'password': 'password123'})
    res_create = client.post('/api/rooms', json={'name': 'SecretRoom', 'description': 'Private', 'room_type': 'private'})
    assert res_create.status_code == 201
    room_id = res_create.json['id']

    # Logout User A
    client.post('/logout', headers={'Accept': 'application/json'})

    # Register & Login User B
    client.post('/register', json={'username': 'userB', 'email': 'userb@example.com', 'password': 'password123'})
    client.post('/login', json={'email': 'userb@example.com', 'password': 'password123'})

    # User B should be denied access to private room (HTTP 403)
    res_access = client.get(f'/api/rooms/{room_id}')
    assert res_access.status_code == 403
