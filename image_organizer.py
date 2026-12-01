import os
import shutil

# Source and destination folders
source_folder = "/storage/emulated/0/Downloaded/Images_To_Move"
destination_folder = "/storage/emulated/0/Downloaded/Moved_Images"

# Create destination folder if it doesn't exist
os.makedirs(destination_folder, exist_ok=True)

# Count moved images
count = 0

print("IMAGE ORGANIZER")
print("========================")

# Check whether source folder exists
if not os.path.exists(source_folder):
    print("Source folder not found!")

else:
    # Find and move JPG and JPEG images
    for filename in os.listdir(source_folder):

        if filename.lower().endswith((".jpg", ".jpeg")):

            source_path = os.path.join(source_folder, filename)
            destination_path = os.path.join(destination_folder, filename)

            shutil.move(source_path, destination_path)

            print(filename, "moved successfully")
            count += 1

    print("------------------------")
    print("Total images moved:", count)
    print("Task completed successfully!")