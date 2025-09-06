import os
import shutil

# Ask user for folder to organize
folder = input("Enter the full path of the folder to organize: ")

# Privacy mode? (Yes/No)
privacy = input("Enable privacy mode? (y/n): ").lower() == 'y'

# Dictionary to define file types and their folders
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Music": [".mp3", ".wav"],
    "Others": []
}

# Ensure folders exist
for folder_name in file_types:
    path = os.path.join(folder, folder_name)
    if not os.path.exists(path):
        os.makedirs(path)

# Organize files
for file in os.listdir(folder):
    file_path = os.path.join(folder, file)
    if os.path.isfile(file_path):
        moved = False
        for folder_name, extensions in file_types.items():
            if any(file.lower().endswith(ext) for ext in extensions):
                new_name = file
                if privacy:
                    # Replace filename with random letters
                    new_name = "".join([chr((ord(c)+3)%256) for c in file])
                shutil.move(file_path, os.path.join(folder, folder_name, new_name))
                moved = True
                break
        if not moved:
            # Move to Others folder
            new_name = file
            if privacy:
                new_name = "".join([chr((ord(c)+3)%256) for c in file])
            shutil.move(file_path, os.path.join(folder, "Others", new_name))

print("Files organized successfully!")
