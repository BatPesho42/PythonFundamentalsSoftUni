import sys
n = int(input())

sum_num = 0
max_num = -sys.maxsize

for _ in range (n):
    new_n = int(input())
    if new_n > max_num:
        max_num = new_n

    sum_num += new_n

half_sum = sum_num - max_num

if half_sum == max_num:
    print(f"Yes\nSum = {half_sum}")
else:
    print(f"No\nDiff = {abs(max_num - half_sum)}")