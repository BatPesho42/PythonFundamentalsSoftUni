def palindrome_checker(numbers_str: str) -> bool:
    numbers = numbers_str.split(", ")
    for num in numbers:
        is_palindrome = num == num[::-1]
        print(is_palindrome)


list_of_integers = input()
palindrome_checker(list_of_integers)

# list_of_integers = input().split(", ")
# for integer in list_of_integers:
#     if integer == integer[::-1]:
#         print("True")
#     else:
#         print("False")
