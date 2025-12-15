n = int(input())

odd_sum = 0
even_sum = 0

for idx in range(n):
    new_num=int(input())
    if idx % 2 == 0:
        odd_sum += new_num

    if idx % 2 == 1:
        even_sum += new_num

if odd_sum == even_sum:
    print(f"Yes\nSum = {even_sum}")

if odd_sum != even_sum:
    print(f"No\nDiff = {abs(odd_sum-even_sum)}")