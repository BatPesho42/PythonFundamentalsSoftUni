def print_board(board_iteration):
    for row in board_iteration:
        print(f"| {' | '.join(row)} |")


def check_for_winner(board_iteration, sign):
    if check_row_winner(board_iteration, sign) or check_col_winner(board_iteration, sign) or check_diagonal_winner(board_iteration, sign):
        return True
    return False


def check_row_winner(board_iteration, sign):
    for row in board_iteration:
        if row.count(sign) == 3:
            return True
    return False


def check_col_winner(board_iteration, sign):
    for col_index in range(3):
        counter = 0
        for row_index in range(3):
            if board_iteration[row_index][col_index] == sign:
                counter += 1
        if counter == 3:
            return True
    return False


def check_diagonal_winner(board_iteration, sign):
    primary = 0
    secondary = 0
    for i in range(3):
        if board_iteration[i][i] == sign:
            primary += 1
        if board_iteration[i][3 - 1 - i] == sign:
            secondary += 1
    if primary == 3 or secondary == 3:
        return True
    return False


player_1_name = input("Player one name: ")
player_2_name = input("Player two name: ")
player_1_sign = input(f"{player_1_name} would you like to play with 'X' or 'O'?").upper()

while player_1_sign not in ['X', 'O']:
    print("Please enter either 'X' or 'O'.")
    player_1_sign = input(f"{player_1_name} would you like to play with 'X' or 'O'?").upper()

player_2_sign = 'O' if player_1_sign == 'X' else 'X'

print("This is the numeration of the board:")
print('| 1 | 2 | 3 |')
print('| 4 | 5 | 6 |')
print('| 7 | 8 | 9 |')

print(f"{player_1_name} starts first!")

turn = 1
board = [[" ", " ", " "] for _ in range(3)]
mapper = {
    1: (0, 0),
    2: (0, 1),
    3: (0, 2),
    4: (1, 0),
    5: (1, 1),
    6: (1, 2),
    7: (2, 0),
    8: (2, 1),
    9: (2, 2)
}

while turn < 10:
    current_player = player_1_name if turn % 2 != 0 else player_2_name
    current_sign = player_1_sign if turn % 2 != 0 else player_2_sign

    try:
        position = int(input(f"{current_player} please choose a free position between [1-9]: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if not (1 <= position <= 9):
        print("Please enter a valid number between 1 and 9.")
        continue

    rol, col = mapper[position]
    if board[rol][col] != " ":
        print("This position is already occupied.")
        continue
    board[rol][col] = current_sign

    if turn >= 5 and check_for_winner(board, current_sign):
        print(f"Congratulations {current_player}! You win!")
        print_board(board)
        break

    turn += 1
    print_board(board)
else:
    print("It's a draw.")