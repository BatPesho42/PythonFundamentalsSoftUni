sequence_of_numbers = input().split(" ")
string_ = list(input())
message = ""

for digit in sequence_of_numbers:
    digit_sum = sum(int(d) for d in digit)
    index = digit_sum % len(string_)
    message += string_.pop(index)
print(message)