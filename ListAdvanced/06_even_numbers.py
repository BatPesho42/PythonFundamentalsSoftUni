numbers_list = [index for index, num in enumerate(map(int, input().split(", "))) if num % 2 == 0]
print(numbers_list)