username = input()
command = input()

while command != "Registration":
    command = command.split()
    if command[0] == "Letters":
        upper_lower = command[1]
        if upper_lower == "Lower":
            username = username.lower()
            print(username)
        else:
            username = username.upper()
            print(username)

    elif command[0] == "Reverse":
        start_index, end_index = map(int, command[1:])
        if 0 <= start_index <= end_index < len(username):
            substring = username[start_index:end_index+1][::-1]
            print(substring)

    elif command[0] == "Substring":
        substring = command[1]
        if substring in username:
            cut_string = username.replace(substring, "")
            print(cut_string)
        else:
            print(f"The username {username} doesn't contain {substring}.")

    elif command[0] == "Replace":
        char = command[1]
        for ch in username:
            if ch == char:
                username = username.replace(ch, "-")
                print(username)
                break

    elif command[0] == "IsValid":
        char = command[1]
        if char in username:
            print("Valid username.")
        else:
            print(f"{char} must be contained in your username.")

    command = input()
