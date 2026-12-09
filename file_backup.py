
import os
import shutil
from datetime import datetime

def create_backup():
    source = input("Enter folder path to backup: ").strip()
    destination = input("Enter backup folder path: ").strip()

    if not os.path.isdir(source):
        print("Source folder does not exist!")
        return

    try:
        os.makedirs(destination, exist_ok=True)

        folder_name = os.path.basename(os.path.normpath(source))
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        backup_name = f"{folder_name}_backup_{timestamp}"
        backup_path = os.path.join(destination, backup_name)

        shutil.copytree(source, backup_path)

        print("\nBackup created successfully!")
        print("Backup location:", backup_path)

    except Exception as error:
        print("Backup failed:", error)


create_backup()
