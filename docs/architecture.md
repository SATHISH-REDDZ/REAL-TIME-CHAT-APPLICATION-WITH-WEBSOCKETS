# Architecture Documentation - Real-Time Chat Application

## System Overview

```
                         ┌───────────────────┐
                         │      Browser      │
                         │ HTML/CSS/JS       │
                         └─────────┬─────────┘
                                   │
                       HTTP + WebSocket
                                   │
                                   ▼
                    ┌────────────────────────┐
                    │     Flask Application  │
                    ├────────────────────────┤
                    │ Authentication         │
                    │ REST Routes            │
                    │ WebSocket Events       │
                    │ Authorization          │
                    │ Error Handling          │
                    └───────────┬────────────┘
                                │
                  ┌─────────────┼─────────────┐
                  │             │             │
                  ▼             ▼             ▼
             Services       Repositories    WebSocket
                  │             │             │
                  └─────────────┼─────────────┘
                                ▼
                       ┌─────────────────┐
                       │    Database     │
                       │ SQLite/Postgres │
                       └─────────────────┘
```

## Architectural Components

1. **Flask Application Factory (`app/factory.py`)**:
   Initializes extensions (SQLAlchemy, LoginManager, SocketIO), registers blueprints, binds middleware, and sets up error handlers.

2. **Layered Domain Pattern**:
   - **Routes Layer (`app/routes/`)**: Receives HTTP requests, validates request params, invokes service layer, returns JSON/HTML.
   - **Service Layer (`app/services/`)**: Implements core business logic (auth checks, presence rules, room membership verification, message dispatching).
   - **Repository Layer (`app/repositories/`)**: Encapsulates DB queries, database state changes, and relationship management.
   - **Models Layer (`app/models/`)**: SQLAlchemy domain models (`User`, `Room`, `RoomMember`, `Message`, `Conversation`, `Notification`).

3. **WebSocket Real-Time Module (`app/websocket/`)**:
   Handles bi-directional Socket.IO connections, room join/leave subscriptions, direct messaging broadcasting, presence tracking (`online`, `away`, `dnd`, `offline`), and instant notifications.
