password = input()
command = input()
while command != 'Complete':
    command = command.split()
    if command[0] == 'Make':
        index = int(command[2])
        if command[1] == 'Upper':
            replaced_letter = password[index].upper()
            password = password[:index] + replaced_letter + password[index + 1:]

        elif command[1] == 'Lower':
            replaced_letter = password[index].lower()
            password = password[:index] + replaced_letter + password[index + 1:]
        print(password)

    elif command[0] == 'Insert':
        index, char = int(command[1]), command[2]
        if index < len(password):
            password = password[:index] + char + password[index:]
            print(password)

    elif command[0] == 'Replace':
        char, value = command[1], int(command[2])
        if char in password:
            char_value = ord(char)
            new_char = chr(char_value + value)
            password = password.replace(char, new_char)
            print(password)

    elif command[0] == 'Validation':
        if len(password) < 8:
            print("Password must be at least 8 characters long!")
        if not password.isalnum() and "_" not in password:
            print("Password must consist only of letters, digits and _!")
        upper_check = False
        lower_check = False
        digits_check = False
        for char in password:
            if char.isupper():
                upper_check = True
            elif char.islower():
                lower_check = True
            elif char.isdigit():
                digits_check = True
        if not upper_check:
            print("Password must consist at least one uppercase letter!")
        if not lower_check:
            print("Password must consist at least one lowercase letter!")
        if not digits_check:
            print("Password must consist at least one digit!")


    command = input()