shopping_list = input().split("!")

while True:
    command = input()
    if command == "Go Shopping!":
        print(", ".join(shopping_list))
        break

    command = command.split(" ")
    item = command[1]
    if command[0] == "Urgent":
        if item not in shopping_list:
            shopping_list.insert(0, item)

    elif command[0] == "Unnecessary":
        if item in shopping_list:
            shopping_list.remove(item)

    elif command[0] == "Correct":
        old_item, new_item = command[1], command[2]
        if old_item in shopping_list:
            for i in range(len(shopping_list)):
                if shopping_list[i] == old_item:
                    shopping_list.remove(old_item)
                    shopping_list.insert(i, new_item)

    elif command[0] == "Rearrange":
        if item in shopping_list:
            for i in range(len(shopping_list)):
                if shopping_list[i] == item:
                    shopping_list.remove(item)
                    shopping_list.append(item)