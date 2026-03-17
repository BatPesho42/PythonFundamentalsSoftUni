n = int(input())

matrix = []
bee = []

for row in range(n):
    matrix.append(list(input()))
    for column in range(n):
        if matrix[row][column] == 'B':
            bee = [row, column]
            matrix[row][column] = '-'

energy = 15
energy_restored = False
nectar = 0
min_amount_of_nectar = 30

mapper = {
    "up": (-1, 0),
    "down": (1, 0),
    "left": (0, -1),
    "right": (0, 1)
}

while True:
    energy -= 1
    command = input()
    move = mapper[command]
    row = (bee[0] + move[0]) % n
    column = (bee[1] + move[1]) % n
    bee = [row, column]

    if matrix[row][column].isdigit():
        nectar += int(matrix[row][column])
        matrix[row][column] = "-"

    elif matrix[row][column] == "H":
        if nectar >= min_amount_of_nectar:
            print(f"Great job, Beesy! The hive is full. Energy left: {energy}")
        else:
            print("Beesy did not manage to collect enough nectar.")
        break


    if energy <= 0:
        if nectar > min_amount_of_nectar and not energy_restored:
            energy_restored = True
            energy = nectar - min_amount_of_nectar
            nectar = 30
        else:
            print("This is the end! Beesy ran out of energy.")
            break
matrix[bee[0]][bee[1]] = "B"

print('\n'.join(''.join(row) for row in matrix))