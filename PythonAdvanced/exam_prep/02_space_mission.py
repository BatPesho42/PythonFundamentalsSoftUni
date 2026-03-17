n = int(input())

matrix = []
space_ship = []

for row in range(n):
    matrix.append(input().split())
    for col in range(n):
        if matrix[row][col] == 'S':
            space_ship = [row, col]
            matrix[row][col] = '.'

resources = 100
destination_reached = False

mapper = {
    "up": (-1, 0),
    "down": (1, 0),
    "left": (0, -1),
    "right": (0, 1)
}

while True:
    command = input()
    move = mapper[command]
    row = space_ship[0] + move[0]
    col = space_ship[1] + move[1]

    if row < 0 or row >= n or col < 0 or col >= n:
        print("Mission failed! The spaceship was lost in space.")
        break

    if matrix[row][col] == 'P':
        resources -= 5
        destination_reached = True
        print(f"Mission accomplished! The spaceship reached Planet B with {resources} resources left.")
        break

    elif matrix[row][col] == 'R':
        resources += 5
        if resources > 100:
            resources = 100

    elif matrix[row][col] == 'M':
        resources -= 10
        matrix[row][col] = '.'

    else:
        resources -= 5

    space_ship = [row, col]

    if resources <= 0:
        print("Mission failed! The spaceship was stranded in space.")
        break

if not destination_reached:
    matrix[space_ship[0]][space_ship[1]] = 'S'

[print(*row) for row in matrix]