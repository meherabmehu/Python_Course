#Create a script that deletes all .tmp files from the current directory using os and os.remove().

import os

# Get the current working directory
current_dir = os.getcwd()

# Loop through all files in the current directory
for file_name in os.listdir(current_dir):
    if file_name.endswith(".tmp"):
        os.remove(file_name)
        print(f"🗑️ Deleted: {file_name}")

print("✅ All .tmp files deleted successfully!")


