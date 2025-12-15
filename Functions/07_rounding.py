given_numbers = input().split()

rounded_numbers = []
for number in given_numbers:
   converted_number = float(number)
   rounded_numbers.append(round(converted_number))

print(rounded_numbers)