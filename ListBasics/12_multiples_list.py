factor = int(input())
count = int(input())
number_list = []

for num in range (factor, (factor * count + 1), factor):
    number_list.append(num)

print(number_list)