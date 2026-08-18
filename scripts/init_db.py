import sys
import os

# Ensure root folder is on sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app
from database.database import init_database

if __name__ == '__main__':
    app = create_app()
    init_database(app)
    print("Database tables initialized successfully.")
