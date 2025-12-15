gifts = input().split()

while True:
    command = input()
    if command == "No Money":
        break

    command_parts = command.split()
    command = command_parts[0]

    if command == "OutOfStock":
        gift_to_remove = command_parts[1]
        for i in range (len(gifts)):
            if gifts[i] == gift_to_remove:
                gifts[i] = "None"
    elif command == "Required":
        gift = command_parts[1]
        index = int(command_parts[2])
        if 0 <= index < len(gifts):
            gifts[index] = gift
    elif command == "JustInCase":
        gift = command_parts[1]
        gifts.pop()
        gifts.append(gift)

final_gifts = []
for gift in gifts:
    if gift != "None":
        final_gifts.append(gift)

print(" ".join(final_gifts))