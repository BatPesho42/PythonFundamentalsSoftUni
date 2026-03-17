n = int(input())

# nums = []
#
# for _ in range(n):
#     data = [int(el) for el in input().split(", ")]
#     nums.extend(data)
#
# print(nums)

matrix = [[int(el) for el in input().split(", ")]for _ in range(n)]
flattened = [el for row in matrix for el in row]

print(flattened)