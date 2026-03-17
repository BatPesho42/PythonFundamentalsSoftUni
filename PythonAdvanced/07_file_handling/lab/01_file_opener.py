import os

from constants import path_to_dir

path = os.path.join(path_to_dir, "07_file_handling", "lab", "text.txt")
try:
    # file = open('test.txt')
    file = open(path)
    print('File found')
    print(file.read())
    file.close()
except FileNotFoundError:
    print('File not found')
