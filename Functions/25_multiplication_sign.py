def multiplication_result(first_number: int, second_number: int, third_number: int) -> str:
    if first_number == 0 or second_number == 0 or third_number == 0:
        return "zero"
    negatives = 0
    for number in (first_number, second_number, third_number):
        if number < 0:
            negatives += 1
    if negatives % 2 != 0:
        return "negative"
    return 'positive'


int_one = int(input())
int_two = int(input())
int_three = int(input())

print(multiplication_result(int_one, int_two, int_three))