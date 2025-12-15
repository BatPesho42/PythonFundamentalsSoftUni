def is_even(checked_number: int) -> bool:
    return checked_number % 2 == 0


numbers_string = input().split()
numbers = []
# for number in numbers_string.split():
#     numbers.append(int(number))
#
# even_numbers = list(filter(is_even, numbers))
# print(even_numbers)

for current_number in numbers_string:
    if is_even(int(current_number)):
        numbers.append(int(current_number))
print(numbers)