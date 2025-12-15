neighbourhood = list(map(int, input().split("@")))
last_position_index = 0
house_index = 0
while True:
    command = input()
    if command == "Love!":
        break

    command = command.split(" ")
    command, length = command[0], int(command[1])

    house_index += length
    if house_index >= len(neighbourhood) or house_index < 0:
        house_index = 0

    if neighbourhood[house_index] == 0:
        print(f"Place {house_index} already had Valentine's day.")
    else:
        neighbourhood[house_index] -= 2
        if neighbourhood[house_index] == 0:
            print(f"Place {house_index} has Valentine's day.")
    last_position_index = house_index

print(f"Cupid's last position was {last_position_index}.")
house_count = len([house for house in neighbourhood if house != 0])
if any(neighbourhood):
    print(f"Cupid has failed {house_count} places.")
else:
    print("Mission was successful.")