n = int(input())

matrix = [[el for el in list(input())] for _ in range(n)]

searched_symbol = input()
position = None
# is_found = False

for row_index in range(n):
    for column_index in range(n):
        if matrix[row_index][column_index] == searched_symbol:
            position = (row_index, column_index)
            print(position)
            exit()
            # is_found = True
            # break
    # if is_found:
    #     break
else:
    print(f"{searched_symbol} does not occur in the matrix")
# if position:
#     print(position)
# else:
#     print(f"{searched_symbol} does not occur in the matrix")