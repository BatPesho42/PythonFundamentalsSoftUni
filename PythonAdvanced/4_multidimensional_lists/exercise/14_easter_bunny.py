n = int(input())

matrix = []

bunny = []

for row in range(n):
    matrix.append(input().split())
    for col in range(n):
        if matrix[row][col] == "B":
            bunny = [row, col]

possible_moves = {
    'down': (1, 0),
    'up': (-1, 0),
    'left': (0, -1),
    'right': (0, 1)
}
max_eggs = -float("inf")
max_direction = ""
max_path = []

for direction, move in possible_moves.items():
    eggs = 0
    current_path = []
    row = bunny[0] + move[0]
    col = bunny[1] + move[1]

    while 0 <= row < n and 0 <= col < n:
        if matrix[row][col] == "X":
            break
        eggs += int(matrix[row][col])
        current_path.append([row, col])
        row += move[0]
        col += move[1]

    if eggs > max_eggs and current_path:
        max_eggs = eggs
        max_direction = direction
        max_path = current_path

print(max_direction)
[print(row) for row in max_path]
print(max_eggs)