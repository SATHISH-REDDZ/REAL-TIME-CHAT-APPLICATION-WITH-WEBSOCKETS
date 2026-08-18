# WebSocket Events Reference

## Event Mapping Table

| Event | Direction | Purpose | Payload Example |
| --- | --- | --- | --- |
| `connect` | Client → Server | Establish WebSocket connection | None |
| `connection_status` | Server → Client | Confirm connection success | `{"status": "connected", "sid": "..."}` |
| `disconnect` | Client → Server | Close WebSocket connection | None |
| `join_room` | Client → Server | Join chat room channel | `{"username": "Sathish", "room": "general"}` |
| `leave_room` | Client → Server | Leave chat room channel | `{"username": "Sathish", "room": "general"}` |
| `send_message` | Client → Server | Transmit real-time message | `{"username": "Sathish", "message": "Hello!", "room": "general"}` |
| `receive_message` | Server → Client | Broadcast message to room | `{"username": "Sathish", "message": "Hello!", "room": "general", "timestamp": "7:20 PM"}` |
| `typing` | Client → Server | Send typing status | `{"username": "Sathish", "room": "general"}` |
| `user_typing` | Server → Client | Display typing indicator | `{"username": "Sathish", "room": "general"}` |
| `stop_typing` | Client → Server | Stop typing status | `{"username": "Sathish", "room": "general"}` |
| `user_stopped_typing` | Server → Client | Hide typing indicator | `{"username": "Sathish", "room": "general"}` |
| `user_online` | Server → Client | Presence: User online | `{"user_id": 1, "username": "Sathish"}` |
| `user_offline` | Server → Client | Presence: User offline | `{"user_id": 1, "username": "Sathish"}` |
