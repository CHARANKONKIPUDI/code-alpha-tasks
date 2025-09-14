import os
import shutil

source_folder = r"C:\Users\banga\OneDrive\Desktop\source"
destination_folder = r"C:\Users\banga\OneDrive\Desktop\destinationn"

if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

for file_name in os.listdir(source_folder):
    if file_name.lower().endswith('.jpg'):
        source_path = os.path.join(source_folder, file_name)
        destination_path = os.path.join(destination_folder, file_name)
        shutil.move(source_path, destination_path)

print("All jpg files have been moved.")

