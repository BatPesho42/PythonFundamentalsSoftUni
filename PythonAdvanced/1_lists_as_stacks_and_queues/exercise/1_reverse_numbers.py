numbers = [int(num) for num in input().split()]

for _ in range(len(numbers)):
    print(numbers.pop(), end=" ")

# numbers = input().split()
#
# stack = []
# while numbers:
#     stack.append(numbers.pop())
#
# print(' '.join(stack))