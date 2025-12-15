string_of_numbers = input().split(", ")
corrected_number = []
for number in string_of_numbers:
    corrected_number.append(int(number))

for number in corrected_number[::-1]:
    if number == 0:
        corrected_number.remove(number)
        corrected_number.append(0)
print(corrected_number)
