def winning_combinations(row_1: list, row_2: list, row_3: list) -> str:
    rows = [row_1, row_2, row_3]

    for row in rows:
        if row[0] == row[1] == row[2] != "0":
            if row[0] == '1':
                return 'First player won'
            return 'Second player won'

    for i in range(3):
        if row_1[i] == row_2[i] == row_3[i] != "0":
            if row_1[i] == '1':
                return 'First player won'
            return 'Second player won'

    if row_1[0] == row_2[1] == row_3[2] != "0":
        if row_1[0] == '1':
            return 'First player won'
        return 'Second player won'

    if row_1[2] == row_2[1] == row_3[0] != "0":
        if row_1[2] == '1':
            return 'First player won'
        return 'Second player won'

    return "Draw!"


first_line = input().split()
second_line = input().split()
third_line = input().split()

print(winning_combinations(first_line, second_line, third_line))