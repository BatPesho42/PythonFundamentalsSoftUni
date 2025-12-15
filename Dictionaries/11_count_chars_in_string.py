input_string = input()
letters = {}

for char in input_string:
    if char not in letters:
        letters[char] = 0
    letters[char] += 1

for char, count in letters.items():
    if char !=  " ":
        print(f"{char} -> {count}")