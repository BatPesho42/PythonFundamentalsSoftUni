def smallest_number_checker(first_number: int , second_number: int , third_number: int) -> int:
    return min(first_number, second_number, third_number)


first_number, second_number, third_number = int(input()), int(input()), int(input())
print(smallest_number_checker(first_number, second_number, third_number))