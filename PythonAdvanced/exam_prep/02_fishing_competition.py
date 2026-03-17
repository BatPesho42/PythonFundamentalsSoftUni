n = int(input())
area = []
ship = []

for row in range(n):
    area.append(list(input()))
    for col in range(n):
        if area[row][col] == "S":
            ship = [row, col]
            area[row][col] = "-"

mapper = {
    "up": (-1, 0),
    "down": (1, 0),
    "left": (0, -1),
    "right": (0, 1),
}

fish = 0
while True:
    command = input()
    if command == "collect the nets":
        break

    move = mapper[command]
    row = (ship[0] + move[0]) % n
    col = (ship[1] + move[1]) % n
    ship = [row, col]

    if area[row][col] == "W":
        fish = 0
        print(f"You fell into a whirlpool! The ship sank and you lost the fish you caught. Last coordinates of the ship: [{ship[0]},{ship[1]}]")
        exit()

    elif area[row][col].isdigit():
        fish += int(area[row][col])
        area[row][col] = "-"

if fish >= 20:
    print("Success! You managed to reach the quota!")
else:
    print(f"You didn't catch enough fish and didn't reach the quota! You need {20-fish} tons of fish more.")
if fish > 0:
    print(f"Amount of fish caught: {fish} tons.")
area[ship[0]][ship[1]] = "S"
for row in area:
    print(''.join(row))