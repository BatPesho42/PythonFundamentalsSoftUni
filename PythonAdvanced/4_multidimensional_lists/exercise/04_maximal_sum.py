rows, columns = map(int, input().split())
matrix = [[int(el) for el in input().split()] for _ in range(rows)]

maximal_sum = -float('inf')
max_row = 0
max_column = 0


for row in range(rows-2):
    for column in range(columns-2):
        current_sum = 0
        for r in range(row, row + 3):
            for c in range(column, column + 3):
                current_sum += matrix[r][c]
        # current_sum = (sum(matrix[r][c] for r in range(row, row + 3)) for c in range(column, column + 3))
        if current_sum > maximal_sum:
            maximal_sum = current_sum
            max_row = row
            max_column = column

print(f'Sum = {maximal_sum}')

max_submatrix = [matrix[row][max_column:max_column+3]for row in range(max_row, max_row+3)]
# max_submatrix = []
# for r in range(max_row, max_row+3):
#     max_submatrix.append(matrix[r][max_column:max_column+3])

for row in max_submatrix:
    print(*row)