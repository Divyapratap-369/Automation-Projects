import os
import shutil

source = input("Enter the source path ")
destination = input("Enter the destination path ")
extension = input("Type the extension for which you want to look for ")

for folder_path, subfolders, filenames in os.walk(source):
    for file in filenames:
        full_source_path = os.path.join(folder_path, file)
        if file.endswith(extension) and folder_path != destination:
            shutil.copy(full_source_path, destination)

print("Search finished.....")
