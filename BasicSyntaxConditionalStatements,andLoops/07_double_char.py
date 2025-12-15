while True:
    input_string = input()

    if input_string == "End":
        break

    if input_string == "SoftUni":
        continue

    doubled_char = ""
    for char in input_string:
        doubled_char += char * 2

    print(doubled_char)
