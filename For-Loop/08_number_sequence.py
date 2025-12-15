import sys
n = int(input())

smallest_n = sys.maxsize
biggest_n = -sys.maxsize

for _ in range (n):
    new_n = int(input())
    if new_n > biggest_n:
        biggest_n = new_n

    if new_n < smallest_n:
        smallest_n = new_n

print(f"Max number: {biggest_n}")
print(f"Min number: {smallest_n}")