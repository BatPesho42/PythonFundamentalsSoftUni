numbers_list = [int(num) for num in input().split()]

while True:
    command = input().split()
    if command[0] == 'end':
        break

    elif command[0] == 'exchange':
        if int(command[1]) < 0 or int(command[1]) >= len(numbers_list):
            print('Invalid index')
            continue

        index = int(command[1])
        numbers_list = numbers_list[index + 1:] + numbers_list[:index + 1]

    elif command[0] == 'max':
        if command[1] == "even":
            even_numbers_list = [even_num for even_num in numbers_list if even_num % 2 == 0]
            if not even_numbers_list:
                print('No matches')
            else:
                max_even = max(even_numbers_list)
                index = len(numbers_list) - 1 - numbers_list[::-1].index(max_even)
                print(index)
        elif command[1] == "odd":
            odd_numbers_list = [odd_num for odd_num in numbers_list if odd_num % 2 != 0]
            if not odd_numbers_list:
                print('No matches')
            else:
                max_odd = max(odd_numbers_list)
                index = len(numbers_list) - 1 - numbers_list[::-1].index(max_odd)
                print(index)

    elif command[0] == 'min':
        if command[1] == "even":
            even_numbers_list = [even_num for even_num in numbers_list if even_num % 2 == 0]
            if not even_numbers_list:
                print('No matches')
            else:
                min_even = min(even_numbers_list)
                index = len(numbers_list) - 1 - numbers_list[::-1].index(min_even)
                print(index)
        elif command[1] == "odd":
            odd_numbers_list = [odd_num for odd_num in numbers_list if odd_num % 2 != 0]
            if not odd_numbers_list:
                print('No matches')
            else:
                min_odd = min(odd_numbers_list)
                index = len(numbers_list) - 1 - numbers_list[::-1].index(min_odd)
                print(index)


    elif command[0] == 'first':
        if command[2] == "even":
            even_numbers_list = [even_num for even_num in numbers_list if even_num % 2 == 0]
            if int(command[1]) > len(numbers_list):
                print("Invalid count")
                continue
            print(even_numbers_list[:int(command[1])])
        elif command[2] == "odd":
            odd_numbers_list = [odd_num for odd_num in numbers_list if odd_num % 2 != 0]
            if int(command[1]) > len(numbers_list):
                print("Invalid count")
                continue
            print(odd_numbers_list[:int(command[1])])

    elif command[0] == 'last':
        if command[2] == "even":
            even_numbers_list = [even_num for even_num in numbers_list if even_num % 2 == 0]
            if int(command[1]) > len(numbers_list):
                print("Invalid count")
                continue
            print(even_numbers_list[-int(command[1]):])

        elif command[2] == "odd":
            odd_numbers_list = [odd_num for odd_num in numbers_list if odd_num % 2 != 0]
            if int(command[1]) > len(numbers_list):
                print("Invalid count")
                continue
            print(odd_numbers_list[-int(command[1]):])
print(numbers_list)