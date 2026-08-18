import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
INSTANCE_DIR = os.path.join(BASE_DIR, 'instance')
os.makedirs(INSTANCE_DIR, exist_ok=True)

db_url = os.getenv("DATABASE_URL", f"sqlite:///{os.path.join(INSTANCE_DIR, 'chat.db')}")
if db_url.startswith("sqlite:///") and not os.path.isabs(db_url[10:]):
    rel_path = db_url[10:]
    abs_db_path = os.path.abspath(os.path.join(BASE_DIR, rel_path))
    os.makedirs(os.path.dirname(abs_db_path), exist_ok=True)
    db_url = f"sqlite:///{abs_db_path.replace(os.sep, '/')}"

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "development-chat-secret-key-32897489")
    SQLALCHEMY_DATABASE_URI = db_url
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # SocketIO Config
    SOCKETIO_CORS_ALLOWED_ORIGINS = "*"
    
    # App Settings
    DEBUG = os.getenv("FLASK_DEBUG", "True").lower() in ("true", "1", "t")
