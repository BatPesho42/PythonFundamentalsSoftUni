from collections import deque

rows, columns = map(int, input().split())
txt = deque(input())

matrix = []

for row in range(rows):
    matrix.append([""] * columns)
    for column in range(columns):
        if row % 2 == 0:
            matrix[row][column] = txt[0]
        else:
            matrix[row][-1 - column] = txt[0]
        txt.rotate(-1)

# for row in matrix:
#     print(*row, sep="")
[print(*row, sep="") for row in matrix]
