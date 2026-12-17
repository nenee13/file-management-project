
from pathlib import Path
import os
import stat
import shutil


def readfielandfolder():
    path = Path('')
    items = list(path.rglob('*'))
    for i, item in enumerate(items):
        print(f"{i+1}  : {item} ")


# ----------------- FILE FUNCTIONS -----------------

def createfile():
    try:
        readfielandfolder()
        name = input("please tell your file name :- ")
        p = Path(name)
        if not p.exists():
            with open(p, "w") as fs:
                data = input("what you want to write in this file :- ")
                fs.write(data)
            print("FILE CREATED SUCCESSFULLY")
        else:
            print("this file already exist")
    except Exception as err:
        print(f"An error occured as {err}")


def readfile():
    try:
        readfielandfolder()
        name = input("which file you want to read :- ")
        p = Path(name)
        if p.exists() and p.is_file():
            with open(p, 'r') as fs:
                data = fs.read()
                print(data)
            print("Readed successfully ")
        else:
            print("the file doesnot exist")
    except Exception as err:
        print(f"An error occured as {err}")


def updatefile():
    try:
        readfielandfolder()
        name = input("tell which file you want to update :- ")
        p = Path(name)
        if p.exists() and p.is_file():
            print("press 1 for changing the name of your file :- ")
            print("press 2 for overwriting the data of your file ")
            print("press 3 for appending some content in your file ")

            res = int(input("tell your response :- "))

            if res == 1:
                name2 = input("tell your new file name :- ")
                p2 = Path(name2)
                p.rename(p2)
                print("File renamed successfully")

            if res == 2:
                with open(p, 'w') as fs:
                    data = input("tell what you want to write this is overwrite the data :- ")
                    fs.write(data)
                print("File overwritten successfully")

            if res == 3:
                with open(p, 'a') as fs:
                    data = input("tell what you want to append :- ")
                    fs.write(" " + data)
                print("Content appended successfully")
        else:
            print("No such file exist")
    except Exception as err:
        print(f"an error occured as {err}")


def deletefile():
    try:
        readfielandfolder()
        name = input("which file you want to delete :- ")
        p = Path(name)
        if p.exists() and p.is_file():
            os.remove(name)
            print("file removes successfully ")
        else:
            print("No such file exist")
    except Exception as err:
        print(f"An error occured as {err}")


# ----------------- FOLDER FUNCTIONS -----------------

def createfolder():
    try:
        readfielandfolder()
        name = input("please tell your folder name :- ")
        p = Path(name)
        if not p.exists():
            p.mkdir(parents=True)
            print("FOLDER CREATED SUCCESSFULLY")
        else:
            print("this folder already exist")
    except Exception as err:
        print(f"An error occured as {err}")


def readfolder():
    try:
        readfielandfolder()
        name = input("which folder you want to read :- ")
        p = Path(name)
        if p.exists() and p.is_dir():
            items = list(p.iterdir())
            if not items:
                print("This folder is empty")
            else:
                for i, item in enumerate(items):
                    print(f"{i+1} : {item}")
            print("Folder read successfully")
        else:
            print("the folder doesnot exist")
    except Exception as err:
        print(f"An error occured as {err}")


def updatefolder():
    try:
        readfielandfolder()
        name = input("tell which folder you want to update :- ")
        p = Path(name)
        if p.exists() and p.is_dir():
            name2 = input("tell your new folder name :- ")
            p2 = Path(name2)
            p.rename(p2)
            print("Folder renamed successfully")
        else:
            print("No such folder exist")
    except Exception as err:
        print(f"An error occured as {err}")



def remove_readonly(func, path, exc):
    os.chmod(path, stat.S_IWRITE)
    func(path)

def deletefolder():
    try:
        readfielandfolder()
        name = input("which folder you want to delete :- ")
        p = Path(name)
        if p.exists() and p.is_dir():
            shutil.rmtree(p, onexc=remove_readonly)
            print("Folder removed successfully")
        else:
            print("No such folder exist")
    except Exception as err:
        print(f"An error occured as {err}")


# ----------------- MAIN MENU -----------------

print("--- FILE OPERATIONS ---")
print("press 1 for creating a file")
print("press 2 for reading a file")
print("press 3 for updating a file")
print("press 4 for deleting a file")

print("\n--- FOLDER OPERATIONS ---")
print("press 5 for creating a folder")
print("press 6 for reading a folder")
print("press 7 for updating (renaming) a folder")
print("press 8 for deleting a folder")

check = int(input("\nplease tell your response :- "))

if check == 1:
    createfile()
elif check == 2:
    readfile()
elif check == 3:
    updatefile()
elif check == 4:
    deletefile()
elif check == 5:
    createfolder()
elif check == 6:
    readfolder()
elif check == 7:
    updatefolder()
elif check == 8:
    deletefolder()
else:
    print("Invalid input!")