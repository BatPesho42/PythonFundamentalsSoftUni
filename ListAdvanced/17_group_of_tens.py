sequence_of_numbers = [int(num) for num in input().split(", ")]
group = 10

while sequence_of_numbers:
    list_of_current_group_numbers = [num for num in sequence_of_numbers if num <= group]
    print(f"Group of {group}'s: {list_of_current_group_numbers}")
    sequence_of_numbers = [num for num in sequence_of_numbers if num not in list_of_current_group_numbers]
    group += 10