n, m = map(int, input().split(', '))

ct = []
bomb = []
matrix = []

for row in range(n):
    matrix.append(list(input()))
    for col in range(m):
        if matrix[row][col] == 'C':
            ct = [row, col]
            matrix[row][col] = '*'
        elif matrix[row][col] == 'B':
            bomb = [row, col]

moves = {
    'up': (-1, 0),
    'down': (1, 0),
    'left': (0, -1),
    'right': (0, 1),
}

timer = 16
killed = False
defused = False
ct_start = ct.copy()
started_defusing = False

while timer != 0 and killed != True and defused != True:
    command = input()

    if command == 'defuse':
        if ct == bomb:
            timer -= 4
            started_defusing = True
            if timer < 0:
                matrix[bomb[0]][bomb[1]] = 'X'
                timer = abs(timer)
                break
            else:
                defused = True
                matrix[bomb[0]][bomb[1]] = 'D'
                break

        else:
            timer -= 2
            continue

    move = moves[command]
    row = ct[0] + move[0]
    col = ct[1] + move[1]

    if not (0 <= row < n and 0 <= col < m):
        timer -= 1
        continue


    if matrix[row][col] == 'T':
        killed = True
        matrix[row][col] = '*'
        break

    ct = [row, col]
    timer -= 1

matrix[ct_start[0]][ct_start[1]] = 'C'

if defused:
    print(f"Counter-terrorist wins!\nBomb has been defused: {timer} second/s remaining.")
elif killed:
    print("Terrorists win!")
elif not defused and not killed:
    if not started_defusing:
        timer = 0
    print(f"Terrorists win!\nBomb was not defused successfully!\nTime needed: {timer} second/s.")

print('\n'.join(''.join(row) for row in matrix))