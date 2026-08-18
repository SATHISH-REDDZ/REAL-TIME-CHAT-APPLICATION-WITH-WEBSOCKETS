import os
import shutil
from datetime import datetime

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DB_PATH = os.path.join(BASE_DIR, 'instance', 'chat.db')
BACKUP_DIR = os.path.join(BASE_DIR, 'instance', 'backups')

def backup_db():
    if not os.path.exists(DB_PATH):
        print(f"No database found at {DB_PATH} to backup.")
        return

    os.makedirs(BACKUP_DIR, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_file = os.path.join(BACKUP_DIR, f"chat_backup_{timestamp}.db")
    shutil.copy2(DB_PATH, backup_file)
    print(f"Database successfully backed up to {backup_file}")

if __name__ == "__main__":
    backup_db()
