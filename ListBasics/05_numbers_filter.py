number_of_lines = int(input())
number_list = []
filtered_lst = []

for number in range(number_of_lines):
    input_number = int(input())
    number_list.append(input_number)

command = input()
if command == 'even':
    for number in number_list:
        if number % 2 == 0:
            filtered_lst.append(number)
elif command == 'odd':
    for number in number_list:
        if number % 2 != 0:
            filtered_lst.append(number)
elif command == 'positive':
    for number in number_list:
        if number >= 0:
            filtered_lst.append(number)
elif command == 'negative':
    for number in number_list:
        if number < 0:
            filtered_lst.append(number)

print(filtered_lst)