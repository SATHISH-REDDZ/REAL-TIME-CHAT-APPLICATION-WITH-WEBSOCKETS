import pytest
from app.models.user import User

def test_registration(client):
    res = client.post('/register', json={
        'username': 'testuser',
        'email': 'testuser@example.com',
        'password': 'password123',
        'bio': 'Developer bio'
    })
    assert res.status_code == 201
    assert res.json['success'] is True

def test_login(client):
    # Register first
    client.post('/register', json={
        'username': 'loginuser',
        'email': 'loginuser@example.com',
        'password': 'password123'
    })
    # Login
    res = client.post('/login', json={
        'email': 'loginuser@example.com',
        'password': 'password123'
    })
    assert res.status_code == 200
    assert res.json['success'] is True

def test_invalid_login(client):
    res = client.post('/login', json={
        'email': 'nonexistent@example.com',
        'password': 'wrongpassword'
    })
    assert res.status_code == 401
    assert res.json['success'] is False

def test_logout(client):
    client.post('/register', json={
        'username': 'logoutuser',
        'email': 'logoutuser@example.com',
        'password': 'password123'
    })
    client.post('/login', json={
        'email': 'logoutuser@example.com',
        'password': 'password123'
    })
    res = client.post('/logout', headers={'Accept': 'application/json'})
    assert res.status_code == 200
