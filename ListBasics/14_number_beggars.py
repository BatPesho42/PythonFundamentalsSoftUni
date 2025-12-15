money_string = input().split(", ")
number_of_beggars = int(input())

money_integers = []
for money in money_string:
    money_integers.append(int(money))

beggars_sums = []
start_index = 0

for beggar in range(number_of_beggars):
    current_sum = 0
    for index in range (start_index, len(money_integers), number_of_beggars):
        current_sum += money_integers[index]
    beggars_sums.append(current_sum)
    start_index += 1

print(beggars_sums)