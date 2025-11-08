import os
import shutil


def move_files_safely(
    file_to_move_path, file_to_move_name, base_folder_path, sub_folder_name
):
    destination_folder = os.path.join(base_folder_path, sub_folder_name)
    destination_file_path = os.path.join(destination_folder, file_to_move_name)
    if not os.path.exists(destination_file_path):
        try:
            shutil.move(file_to_move_path, destination_file_path)
        except PermissionError:
            print(f"File Permission denied {file_to_move_name}")


folder_names = [
    "Images",
    "Apps",
    "Documents",
    "Zips",
    "Large_Files",
    "Miscellaneous",
    "Movies",
    "videos",
]
target_folder = input("Please Enter the path: ")
for folder in folder_names:
    folder_full_path = os.path.join(target_folder, folder)
    if not os.path.exists(folder_full_path):
        try:
            os.mkdir(folder_full_path)
        except FileNotFoundError:
            print("File not found")
            exit()

try:
    files = os.listdir(target_folder)
except FileNotFoundError:
    print("File Not Found")
    exit()

for file_name in files:
    full_path = os.path.join(target_folder, file_name)
    if os.path.isfile(full_path):
        get_size = os.path.getsize(full_path) / (1024 * 1024)
        if file_name.endswith(".exe") or file_name.endswith(".apk"):
            move_files_safely(full_path, file_name, target_folder, "Apps")
        elif (
            file_name.endswith(".pdf")
            or file_name.endswith(".doc")
            or file_name.endswith(".docx")
            or file_name.endswith(".txt")
            or file_name.endswith(".xlsx")
            or file_name.endswith(".ppt")
            or file_name.endswith(".pptx")
            or file_name.endswith(".csv")
        ):
            move_files_safely(full_path, file_name, target_folder, "Documents")
        elif (
            file_name.endswith(".zip")
            or file_name.endswith(".rar")
            or file_name.endswith(".7z")
            or file_name.endswith(".zipx")
        ):
            move_files_safely(full_path, file_name, target_folder, "Zips")
        elif file_name.endswith(".mkv") or file_name.endswith(".mp4"):
            move_files_safely(full_path, file_name, target_folder, "Movies")
        elif (
            file_name.endswith(".png")
            or file_name.endswith(".jpg")
            or file_name.endswith(".jpeg")
            or file_name.endswith(".ico")
        ):
            move_files_safely(full_path, file_name, target_folder, "Images")
        else:
            move_files_safely(full_path, file_name, target_folder, "Miscellaneous")
