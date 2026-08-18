# Production Deployment & Scaling Guide

## 1. Local Development Setup
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python database/seed.py
python app.py
```

## 2. Docker & Docker Compose
```bash
docker-compose up --build -d
```

## 3. Production Scaling Architecture (Redis + PostgreSQL)

```
                    INTERNET
                       │
                       ▼
                 ┌───────────┐
                 │   HTTPS   │
                 │   Nginx   │
                 └─────┬─────┘
                       │
             ┌─────────┴─────────┐
             ▼                   ▼
        Flask Server 1      Flask Server 2
             │                   │
             └─────────┬─────────┘
                       ▼
                    Redis
                       │
                       ▼
                  PostgreSQL
                       │
                       ▼
               S3 Object Storage
```

- **PostgreSQL**: Replaces SQLite for concurrent workloads. `DATABASE_URL=postgresql://user:pass@host:5432/chatdb`
- **Redis Pub/Sub**: Message broker between multiple Socket.IO workers. `socketio = SocketIO(app, message_queue='redis://localhost:6379/0')`
