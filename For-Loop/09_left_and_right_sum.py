n = int(input())

left_sum = 0
right_sum = 0

for idx in range(n*2):
    new_num = int(input())
    if idx < n:
        left_sum += new_num
    else:
        right_sum += new_num

if left_sum == right_sum:
    print(f"Yes, sum = {right_sum}")

else:
    print(f"No, diff = {abs(right_sum - left_sum)}")