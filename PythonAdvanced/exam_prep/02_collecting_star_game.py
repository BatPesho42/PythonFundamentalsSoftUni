n = int(input())

matrix = []
player = []
stars = 2

for row in range(n):
    matrix.append(input().split())
    for column in range(n):
        if matrix[row][column] == "P":
            matrix[row][column] = "."
            player = [row, column]

mapper = {
    'up': (-1, 0),
    'down': (1, 0),
    'left': (0, -1),
    'right': (0, 1),
}

while stars != 0 and stars != 10:
    command = input()
    move = mapper[command]
    row = player[0] + move[0]
    col = player[1] + move[1]

    if not (0 <= row < n and 0 <= col < n):
        player = [0, 0]
        if matrix[0][0] == "*":
            matrix[0][0] = "."
            stars += 1

    elif matrix[row][col] == "*":
        matrix[row][col] = "."
        player = [row, col]
        stars += 1

    elif matrix[row][col] == "#":
        stars -= 1

    else:
        player = [row, col]

matrix[player[0]][player[1]] = "P"

if stars >= 10:
    print("You won! You have collected 10 stars.")
else:
    print("Game over! You are out of any stars.")
print(f"Your final position is {player}")
[print(*row) for row in matrix]