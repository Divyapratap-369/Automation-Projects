from datetime import date
import os
import shutil
import datetime

source = input("Enter the Source Path: ")
destination = input("Enter the destination Path: ")
now = datetime.datetime.now()
date_string = now.strftime('%Y-%m-%d %H:%M:%S')
files_copied = 0

#To Create log file to keep track of backups and error
log_file_path = os.path.join(destination, "backup_log.txt")
with open(log_file_path,"a") as f:
    f.write(f"Backup of date: {date_string}\n")

for folder_path, subfolders, filenames in os.walk(source):
    relative_path = os.path.relpath(folder_path, source)

    # Build the new destination path
    new_destination_folder = os.path.join(destination, relative_path)

    # create that new folder if it doesn't already exist
    if not os.path.exists(new_destination_folder):
        os.mkdir(new_destination_folder)

    for file in filenames:
        full_source_file_path = os.path.join(folder_path, file)
        full_destination_file_path = os.path.join(new_destination_folder, file)
        if not os.path.exists(full_destination_file_path) or os.path.getmtime(
            full_source_file_path
        ) > os.path.getmtime(full_destination_file_path):
            try:
                shutil.copy(full_source_file_path, new_destination_folder)
                files_copied = files_copied + 1
                with open (log_file_path, "a") as f:
                    log_entry_path = os.path.join(relative_path, file)
                    f.write(f"Copied: {log_entry_path}\n")
            except Exception as e:
                with open (log_file_path, "a") as f:
                    log_entry_path = os.path.join(relative_path, file)
                    f.write(f"An error has occured {e} while copying: {log_entry_path}")

with open (log_file_path, "a") as f:
    f.write(f"Total: {files_copied}")

    