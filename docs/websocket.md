# WebSocket Protocol Documentation

## Connection Events

- `connect`: Authenticates user socket connection, sets presence status to `online`, joins personal channel `user_<id>`.
- `disconnect`: Updates user status to `offline` and updates `last_seen` timestamp.

## Client Emitted Events

- `join_room`: `{ "room_id": 1 }` -> Connects client socket to room channel `room_<id>`.
- `leave_room`: `{ "room_id": 1 }` -> Removes client socket from room channel.
- `send_message`: `{ "room_id": 1, "content": "Hello World" }` -> Persists and broadcasts message to `room_<id>`.
- `send_dm`: `{ "recipient_id": 2, "content": "Hey Rahul" }` -> Persists DM and emits to `user_<sender_id>` and `user_<recipient_id>`.
- `status_change`: `{ "status": "dnd" }` -> Updates presence to `online`/`away`/`dnd`/`offline` and broadcasts update.

## Server Emitted Events

- `new_message`: Emitted to room listeners when a new room message is published.
- `new_direct_message`: Emitted to sender & recipient personal sockets.
- `user_presence_change`: Broadcast to all connected clients when a user's presence updates.
- `new_notification`: Emitted to target user socket for real-time toast alerts.
