first_string = input()
second_string = input()


for char_index in range (0, len(first_string)):
    left_part = second_string[: char_index + 1]
    right_part = first_string[char_index + 1:]

    if first_string[char_index] != second_string[char_index]:
     print(left_part + right_part)