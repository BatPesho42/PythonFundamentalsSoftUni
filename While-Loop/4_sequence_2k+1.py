n = int(input())
next_n = 0

while next_n <= n:
    next_n = (next_n * 2) + 1
    if next_n > n:
        break
    print(next_n)