# Real-Time Chat Application with WebSockets

A full-stack, real-time chat platform built with Python, Flask, Flask-SocketIO, Flask-SQLAlchemy, Flask-Login, and modern Vanilla CSS & JavaScript.

## Overview
This platform allows authenticated users to register, log in, manage their profiles, set bio/presence status (Online, Away, DND, Offline), join public/private chat rooms, send direct messages, receive real-time notifications, and view persistent chat history.

## Features
- **Authentication & Security**: Registration, Login, Logout, Password Hashing with Werkzeug, Password Reset/Change, and Session Protection.
- **User Profiles & Presence**: Custom bio, live presence updates (Online, Away, DND, Offline), and last seen tracking.
- **Rooms & Authorization**: Browse public rooms, create rooms, joined membership controls for private rooms.
- **Real-Time WebSockets**: Instant room chat and 1-on-1 direct messaging via Flask-SocketIO.
- **Message Persistence**: Database storage with SQLite (Dev) / PostgreSQL (Prod) support.
- **Real-Time Notifications**: Instant toast alerts when new DMs arrive.
- **Modern Responsive Design**: Dark glassmorphic theme with clean layout.

## Architecture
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

## Technology Stack
- **Backend**: Python 3.11+, Flask, Flask-SQLAlchemy, Flask-Login, Flask-SocketIO, Werkzeug, python-dotenv
- **Frontend**: HTML5, CSS3 (Vanilla Dark Glassmorphism), JavaScript (ES6+), Socket.IO Client
- **Database**: SQLite (Development), PostgreSQL (Production)
- **Deployment & Tooling**: Docker, Pytest, Git

## Project Structure
```
REAL-TIME-CHAT-APPLICATION/
├── app/
│   ├── __init__.py
│   ├── factory.py
│   ├── extensions.py
│   ├── errors.py
│   ├── middleware.py
│   ├── routes/
│   │   ├── auth_routes.py
│   │   ├── user_routes.py
│   │   ├── room_routes.py
│   │   ├── message_routes.py
│   │   └── notification_routes.py
│   ├── websocket/
│   │   ├── events.py
│   │   ├── handlers.py
│   │   └── presence.py
│   ├── models/
│   │   ├── user.py
│   │   ├── room.py
│   │   ├── room_member.py
│   │   ├── message.py
│   │   ├── conversation.py
│   │   └── notification.py
│   ├── services/
│   │   ├── auth_service.py
│   │   ├── user_service.py
│   │   ├── room_service.py
│   │   ├── message_service.py
│   │   ├── notification_service.py
│   │   └── presence_service.py
│   ├── repositories/
│   │   ├── user_repository.py
│   │   ├── room_repository.py
│   │   ├── message_repository.py
│   │   └── notification_repository.py
│   └── utils/
│       ├── validators.py
│       ├── decorators.py
│       └── security.py
├── database/
│   ├── database.py
│   ├── schema.sql
│   └── seed.py
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── forgot_password.html
│   ├── reset_password.html
│   ├── dashboard.html
│   ├── chat.html
│   ├── profile.html
│   ├── rooms.html
│   └── error.html
├── static/
│   ├── css/
│   └── js/
├── tests/
│   ├── test_auth.py
│   ├── test_users.py
│   ├── test_rooms.py
│   ├── test_messages.py
│   └── test_websocket.py
├── docs/
├── scripts/
│   ├── init_db.py
│   └── seed_db.py
├── Dockerfile
├── run.py
├── config.py
├── .env.example
├── requirements.txt
└── README.md
```

## Installation

1. Clone repository:
   ```bash
   git clone <YOUR_REPOSITORY_URL>
   cd REAL-TIME-CHAT-APPLICATION
   ```

2. Create & activate virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On Linux/macOS:
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Environment Variables
Copy `.env.example` to `.env`:
```env
SECRET_KEY=your-super-secret-key
DATABASE_URL=sqlite:///instance/chat.db
FLASK_DEBUG=True
```

## Database Setup
To initialize and seed default channels/users:
```bash
python scripts/init_db.py
python scripts/seed_db.py
```

## Running the Application
Start the server using `run.py`:
```bash
python run.py
```
Open your browser at `http://127.0.0.1:5000`.

## WebSocket Architecture
Detailed WebSocket events and payload structures can be found in [`docs/websocket.md`](docs/websocket.md).

## API Documentation
Complete REST API routes and specifications are available in [`docs/api.md`](docs/api.md).

## Authentication
Authentication is implemented via Flask-Login and Werkzeug password hashing. Unauthenticated users are redirected to `/login`.

## Authorization
Room authorization ensures private channels are restricted to authorized members only using `@room_access_required` decorators.

## Testing
Run automated unit and integration tests using Pytest:
```bash
pytest
```

## Screenshots
*(Add screenshots of Chat Dashboard, Rooms Directory, and User Profile here)*

## Deployment
Build and run using Docker:
```bash
docker build -t realtime-chat .
docker run -p 5000:5000 realtime-chat
```

## Security
- Passwords stored as secure hashes (`generate_password_hash`).
- `.env` excluded from version control.
- Input validation on email, username, and message length.
- HTML content sanitization to prevent XSS.

## Future Enhancements
- Message editing and deletion reactions.
- Typing indicators and read receipts.
- File and image attachment uploads.
- Redis Pub/Sub multi-server scaling.

## Contributing
Pull requests are welcome! Please ensure tests pass before submitting.

## License
MIT License.

## Author
Built by Sathish Reddy.
