import os

# Path to folder containing files
folder_path = "files"

# New name prefix
new_name = "Autumation"

# Get list of files
files = os.listdir(folder_path)

count = 1

for file in files:
    old_path = os.path.join(folder_path, file)
    
    # Get file extension
    extension = os.path.splitext(file)[1]
    
    new_file_name = f"{new_name}_{count}{extension}"
    new_path = os.path.join(folder_path, new_file_name)
    
    os.rename(old_path, new_path)
    
    count += 1

print("Files renamed successfully!")
