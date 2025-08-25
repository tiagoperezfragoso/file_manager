import os
import shutil
from pathlib import Path

categories = {
    "Images" : [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".doc", ".docx", ".txt"],
    "Sheets": [".xlsx", ".csv"],
    "Videos" : [".mp4", ".avi", ".mkv"],
    "Audios": [".mp3", ".wav"],
    "Compressed": [".zip", ".rar"],
    "Others": [] #for the files with the type outside the ones listed above
}

def org_folder(folders_path):
    #organize the files from the folder into subfolders separated in categories
    folder = Path(path)

    if not folder.exists():
        print("The folder doesn't exist")

    #run over all the files from the folder
    for file in folder.iterdir():
        if file.is_file():
            move_file(file, folder)

def move_file(file, folder_base):

    #getting the file extension
    extension = file.suffix.lower()
    category_found = False

    for category, extensions in categories.items():
        if extension in extensions:
            dest = folder_base / category
            dest.mkdir(exist_ok=True)
            shutil.move(str(file), dest / file.name)
            print(f'{file.name} --> {category}')
            category_found = True
            break

    if not category_found:
        dest = folder_base / "Others"
        dest.mkdir(exist_ok=True)
        shutil.move(str(file), dest / file.name)
        print(f'{file.name} -')

if __name__ == "__main__":
    path = input("Input the folder path that you want to organize: ")
    org_folder(path)
    print('The process to organize the folder was completed successfully!')

