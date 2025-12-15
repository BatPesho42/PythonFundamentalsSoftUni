divisor = int(input())
boundary = int(input())

largest_int = 0

for n in range(1, boundary + 1):
    if n % divisor == 0:
        largest_int = n

print(largest_int)