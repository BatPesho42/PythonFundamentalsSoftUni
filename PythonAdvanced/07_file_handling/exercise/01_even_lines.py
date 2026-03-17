import os

from constants import path_to_dir

path = os.path.join(path_to_dir, "07_file_handling", "exercise", "text.txt")

with open(path) as f:
    for idx, line in enumerate(f):
        if idx % 2 == 0:
            for ch in "-,.!?":
                line = line.replace(ch, "@")
            print(" ".join(reversed(line.split())))
