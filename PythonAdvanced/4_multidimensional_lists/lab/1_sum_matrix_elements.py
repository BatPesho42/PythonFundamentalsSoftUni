rows, columns = map(int, input().split(', '))
matrix = []
total = 0

for _ in range(rows):
    matrix_data = [int(el) for el in input().split(", ")]
    matrix.append(matrix_data)
    total += sum(matrix_data)

print(total)
print(matrix)