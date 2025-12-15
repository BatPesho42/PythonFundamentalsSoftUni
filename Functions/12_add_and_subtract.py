def sum_numbers(first_integer: int, second_integer: int) -> int:
    return first_integer + second_integer


def subtract(first_integer: int, second_integer: int) -> int:
    return first_integer - second_integer

def add_and_subtract(first_integer: int, second_integer: int, third_integer: int) -> int:
    returned_result = sum_numbers(first_integer, second_integer)
    final_result = subtract(returned_result, third_integer)
    return final_result


first_number, second_number, third_number = int(input()), int(input()), int(input())
result = add_and_subtract(first_number, second_number, third_number)
print(result)