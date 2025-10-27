#Write a Python command-line tool that takes a folder name and prints the total size of all files inside it (use os.path.getsize()).

import os
import sys

# Ask user or take folder name from command line argument
if len(sys.argv) < 2:
    folder = input("Enter folder path: ")
else:
    folder = sys.argv[1]

# Initialize total size
total_size = 0

# Walk through all files in the folder
for root, dirs, files in os.walk(folder):
    for file in files:
        file_path = os.path.join(root, file)
        total_size += os.path.getsize(file_path)

print(f"📁 Total size of all files in '{folder}' = {total_size} bytes")

