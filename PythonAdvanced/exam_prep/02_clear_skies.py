n = int(input())
airspace = []
jet = []
enemy_counter = 0

for row in range(n):
    airspace.append(list(input()))
    for col in range(n):
        if airspace[row][col] == "J":
            airspace[row][col] = "-"
            jet = [row, col]
        if airspace[row][col] == "E":
            enemy_counter += 1

moves = {
    'up': (-1, 0),
    'down': (1, 0),
    'left': (0, -1),
    'right': (0, 1)
}

armor = 300

while enemy_counter != 0:
    command = input()
    move = moves[command]
    row = move[0] + jet[0]
    col = move[1] + jet[1]

    jet = [row, col]

    if airspace[row][col] == "R":
        armor = 300
        airspace[row][col] = "-"

    elif airspace[row][col] == "E":
        if armor == 100:
            print(f"Mission failed, your jetfighter was shot down! Last coordinates {jet}!")
            break
        else:
            armor -= 100
            airspace[row][col] = "-"
            enemy_counter -= 1

else:
    print("Mission accomplished, you neutralized the aerial threat!")

airspace[jet[0]][jet[1]] = "J"
for row in airspace:
    print("".join(row))