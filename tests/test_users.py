import pytest

def test_profile_access(client):
    # Unauthenticated
    res = client.get('/api/users/1')
    assert res.status_code == 401

def test_profile_update(client):
    # Register & Login
    client.post('/register', json={
        'username': 'profileuser',
        'email': 'profileuser@example.com',
        'password': 'password123'
    })
    client.post('/login', json={
        'email': 'profileuser@example.com',
        'password': 'password123'
    })

    res = client.post('/profile/edit', json={
        'username': 'profileuser_updated',
        'bio': 'Updated software engineer',
        'status': 'dnd'
    })
    assert res.status_code == 200
    assert res.json['user']['username'] == 'profileuser_updated'
    assert res.json['user']['status'] == 'dnd'
