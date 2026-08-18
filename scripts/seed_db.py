import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app
from database.seed import seed_database

if __name__ == '__main__':
    app = create_app()
    seed_database(app)
    print("Database seeding completed.")
