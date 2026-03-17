import os

from constants import path_to_dir

from string import punctuation

path = os.path.join(path_to_dir, "07_file_handling", "exercise", "text.txt")

with open(path) as f, open("output.txt", "w") as of:
    result = []
    for row_idx, line in enumerate(f):
        letter_count = 0
        punctuation_count = 0
        for char in line:
            if char.isalpha():
                letter_count += 1
            # elif not char.isalpha() and not char == "\n" and not char.isdigit() and not char.isspace():
            elif char in punctuation:
                punctuation_count += 1

        result.append(f"Line {row_idx + 1}: {line} ({letter_count})({punctuation_count})")

    of.write("\n".join(result))