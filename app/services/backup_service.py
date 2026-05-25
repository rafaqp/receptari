import os
import shutil
import datetime
from app.database.connection import DB_FILE

class BackupService:
    @staticmethod
    def create_backup() -> bool:
        try:
            backup_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'backups')
            if not os.path.exists(backup_dir):
                os.makedirs(backup_dir)

            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_filename = f"recetario_backup_{timestamp}.db"
            backup_path = os.path.join(backup_dir, backup_filename)

            if os.path.exists(DB_FILE):
                shutil.copy2(DB_FILE, backup_path)
                return True
            return False
        except Exception as e:
            print(f"Error creating backup: {e}")
            return False
