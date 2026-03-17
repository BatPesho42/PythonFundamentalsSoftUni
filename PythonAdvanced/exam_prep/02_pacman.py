n = int(input())
field = []
pacman = []
uncollected_stars = 0
for row in range(n):
    field.append(list(input()))
    for col in range(n):
        if field[row][col] == "*":
            uncollected_stars += 1
        elif field[row][col] == "P":
            field[row][col] = "-"
            pacman = [row,col]

health = 100
immune = False
collected_stars = 0
moves = {
    "up": (-1, 0),
    "down": (1, 0),
    "left": (0, -1),
    "right": (0, 1)
}

while health > 0 and uncollected_stars != collected_stars:
    command = input()
    if command == "end":
        break

    move = moves[command]
    row = (pacman[0] + move[0]) % n
    col = (pacman[1] + move[1]) % n

    pacman = [row,col]

    if field[row][col] == "*":
        collected_stars += 1
        field[row][col] = "-"

    elif field[row][col] == "F":
        immune = True
        field[row][col] = "-"

    elif field[row][col] == "G":
        field[row][col] = "-"
        if not immune:
            health -= 50
        else:
            immune = False

field[pacman[0]][pacman[1]] = "P"
if health == 0:
    print(f"Game over! Pacman last coordinates [{pacman[0]},{pacman[1]}]")
elif collected_stars == uncollected_stars:
    print("Pacman wins! All the stars are collected.")
else:
    print("Pacman failed to collect all the stars.")

print(f"Health: {health}")
if collected_stars != uncollected_stars:
    print(f"Uncollected stars: {uncollected_stars - collected_stars}")

for row in field:
    print(''.join(row))