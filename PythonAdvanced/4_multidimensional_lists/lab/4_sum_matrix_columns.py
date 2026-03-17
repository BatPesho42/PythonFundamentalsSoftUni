rows, columns = [int(el) for el in input().split(', ')]

matrix = [[int(el) for el in input().split()] for _ in range(rows)]

for column_index in range(columns):
    column_sum = 0
    for row_index in range(rows):
        column_sum += matrix[row_index][column_index]
    print(column_sum)