

import os
import shutil

#path to folder containing files to organize
file_path = r"C:\Users\DELL\Documents\LEARN\LEARN PYTHON\automatic file sorter"

print(os.listdir(file_path))

#Folder names to create if thye dont already exist
folder_names = ["csv files", "image files", "text files"]

for folder in folder_names:
    if not os.path.exists (file_path + "/" + folder):
        print(f"Creating Folder: {folder}")
        os.makedirs(file_path + "/" + folder)

# get all the files in the folder
file_names = os.listdir(file_path)
image_extensions = (".jpeg", ".png", ".jpg")

for file in file_names:
    if file.endswith (".csv"):
        shutil.move (file_path + "/" + file, file_path + "/csv files/" + file)
        print(f"Moving {file} to {file_path + '/csv files/' + file}")
    elif file.endswith (".txt"):
        shutil.move (file_path + "/" + file, file_path + "/text files/" + file)
        print(f"Moving {file} to {file_path + '/text files/' + file}")
    elif file.endswith(image_extensions):
        shutil.move (file_path + "/" + file, file_path + "/image files/" + file)
        print(f"Moving {file} to {file_path + '/image files/' + file}")
    else:
        print("files were not moved")



