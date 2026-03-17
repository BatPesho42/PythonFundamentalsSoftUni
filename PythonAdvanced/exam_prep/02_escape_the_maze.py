n = int(input())

maze = []
player = []

for row in range(n):
    maze.append(list(input()))
    for column in range(n):
        if maze[row][column] == "P":
            player = [row, column]
            maze[row][column] = "-"

moves = {
    "up": (-1, 0),
    "down": (1, 0),
    "left": (0, -1),
    "right": (0, 1)
}

health = 100

while health > 0:
    command = input()
    move = moves[command]
    row = move[0] + player[0]
    column = move[1] + player[1]

    if not (0 <= row < n and 0 <= column < n):
        continue

    player = [row, column]

    if maze[row][column] == "M":
        health -= 40
        if health > 0:
            maze[row][column] = "-"
        else:
            health = 0
            print("Player is dead. Maze over!")
            break

    elif maze[row][column] == "H":
        health += 15
        maze[row][column] = "-"
        if health > 100:
            health = 100

    elif maze[row][column] == "X":
        print("Player escaped the maze. Danger passed!")
        break

maze[player[0]][player[1]] = "P"
print(f"Player's health: {health} units")
print('\n'.join(''.join(row) for row in maze))