row, columns = map(int, input().split(', '))

matrix = [[int(el) for el in input().split(', ')] for _ in range(row)]

max_sum = -9999999999
sub_matrix = []

for row_index in range(row - 1):
    for column_index in range(columns - 1):
        current_elem = matrix[row_index][column_index]
        next_elem = matrix[row_index][column_index + 1]
        bellow_elem = matrix[row_index + 1][column_index]
        diagonal_elem = matrix[row_index + 1][column_index + 1]

        sum_elem = current_elem + next_elem + bellow_elem + diagonal_elem
        if sum_elem > max_sum:
            max_sum = sum_elem
            sub_matrix = [[current_elem, next_elem],
                          [bellow_elem, diagonal_elem]]

print(*sub_matrix[0])
print(*sub_matrix[1])
print(max_sum)
