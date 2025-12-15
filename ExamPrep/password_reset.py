password = input()
command = input()
while command != 'Done':
    command = command.split()
    if command[0] == "TakeOdd":
        password = password[1::2]
        print(password)

    elif command[0] == "Cut":
        index, length = map(int, command[1:])
        cut = password[index:index + length]
        password = password.replace(cut, "", 1)
        print(password)


    elif command[0] == "Substitute":
        substring, substitute = map(str, command[1:])
        if substring in password:
            password = password.replace(substring, substitute)
            print(password)
        else:
            print("Nothing to replace!")

    command = input()

print(f"Your password is: {password}")