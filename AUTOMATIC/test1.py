import os 
import torch
from transformers import pipeline
import shutil
os.chdir('D:\\test')

location = 'D:\\test'
os.chdir(location)
for root, dirs, files in os.walk(location):
    print(f"Root: {root}")
    print(f"Folders: {dirs}")
    print(f"Files: {files}")

def organise():
    for root, dirs, files in os.walk(location):
        try :
            os.mkdir(os.path.join('Text Files'))
        except FileExistsError:
            pass
        try :
            os.mkdir(os.path.join('Image Files'))
        except FileExistsError:
            pass
        try :
            os.mkdir(os.path.join('PDF Files'))
        except FileExistsError:
            pass
        try :
            os.mkdir(os.path.join('Other Files'))
        except FileExistsError:
            pass
        for file in files:
            if file.endswith('.txt'):
                shutil.move(os.path.join(root, file), os.path.join('Text Files', file))
            elif file.endswith('.jpg') or file.endswith('.png'):
                shutil.move(os.path.join(root, file), os.path.join('Image Files', file))
            elif file.endswith('.pdf'):
                shutil.move(os.path.join(root, file), os.path.join('PDF Files', file))
            else:
                shutil.move(os.path.join(root, file), os.path.join('Other Files', file))
        # add for python and other code


def chech (): # look what is the txt files in the folder 
    number = -1
    location = 'D:\\test\\Text Files'
    os.chdir(location)
    for root, dirs, files in os.walk(location):
        for file in files:
            number = number + 1
            file =files[number]
            with open(f"{file}", "r") as file:
                content = file.read()
            print(content)

chech()
 