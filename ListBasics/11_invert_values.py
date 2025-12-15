number_list = input().split()

opposites = []

for number in number_list:
    opposite_number = -int(number)
    opposites.append(opposite_number)

print(opposites)