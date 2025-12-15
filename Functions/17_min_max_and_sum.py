numbers_sequence = input()
numbers_as_integers = list(map(int, numbers_sequence.split()))

minimum_number = min(numbers_as_integers)
maximum_number = max(numbers_as_integers)
sum_of_all_numbers = sum(numbers_as_integers)

print(f"The minimum number is {minimum_number}")
print(f"The maximum number is {maximum_number}")
print(f"The sum number is: {sum_of_all_numbers}")
