n = int(input())

matrix = [[int(el) for el in input().split()] for _ in range(n)]
diagonal_sum = 0

for i in range(n-1, -1, -1):
    diagonal_sum += matrix[i][n-1-i]

print(diagonal_sum)