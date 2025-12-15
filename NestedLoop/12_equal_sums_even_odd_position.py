n1 = int(input())
n2 = int(input())

for n in range (n1, n2 + 1):
    even_sum = 0
    odd_sum = 0

    for index, value in enumerate(str(n)):

        if index % 2 == 0:
            even_sum += int(value)
        else:
            odd_sum += int(value)

    if even_sum == odd_sum:
        print(n, end=" ")