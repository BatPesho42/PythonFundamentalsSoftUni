key = int(input())
number_of_lines = int(input())

for i in range(number_of_lines):
    input_letter = input()
    print(chr(ord(input_letter) + key), end="")