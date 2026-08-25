import os
import shutil
import datetime

source_dir = r"C:\Users\Pranav\Desktop\automated file backup"
destination_dir = r"C:\Users\Pranav\Desktop\backups"


def copy_folder_to_directory(source, destination):
    today = datetime.date.today()
    backup_dir = os.path.join(destination, str(today))

    try:
        shutil.copytree(source, backup_dir)
        print(f"Folder copied to: {backup_dir}")

    except FileExistsError:
        print(f"Backup already exists: {backup_dir}")


copy_folder_to_directory(source_dir, destination_dir)