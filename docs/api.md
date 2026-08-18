# REST API Documentation

## Authentication Endpoints

- `POST /api/auth/register` - Create new user account.
- `POST /api/auth/login` - Authenticate user & open session.
- `POST /api/auth/logout` - Destroy active session.

## Users Endpoints

- `GET /api/users` - Search or list active users.
- `GET /api/users/<id>` - Retrieve user profile.
- `PUT /api/users/<id>` - Update user profile & status.

## Rooms Endpoints

- `GET /api/rooms` - List public/member rooms.
- `POST /api/rooms` - Create a new room.
- `GET /api/rooms/<id>` - Get room details & member list.
- `POST /api/rooms/<id>/join` - Join public room.
- `POST /api/rooms/<id>/leave` - Leave room.

## Messages Endpoints

- `GET /api/messages/<room_id>` - Fetch paginated room message history.
- `POST /api/messages` - Send a room or direct message.
- `GET /api/conversations` - List active direct message conversations.
- `GET /api/conversations/<user_id>/messages` - Fetch direct message history.

## Notifications Endpoints

- `GET /api/notifications` - Get user notifications.
- `PUT /api/notifications/<id>/read` - Mark notification as read.
- `POST /api/notifications/read-all` - Mark all notifications read.
