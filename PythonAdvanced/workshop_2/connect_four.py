class InvalidColumnError(Exception):
    pass


class FullColumnError(Exception):
    pass


def create_matrix(rows: int, cols: int)-> list:
    return [[0 for _ in range(cols)] for _ in range(rows)]


def print_matrix(current_matrix: list) -> None:
    for row in current_matrix: #[print(row) for row in matrix]
        print(row)


def validate_column_choice(column, max_index):
    if not (0 <= column < max_index):
        raise InvalidColumnError


def place_player_choice(mtx, col, player_n):
    for row in range(len(mtx) -1, -1, -1):
        if mtx[row][col] == 0:
            mtx[row][col] = player_n
            return row, col
    raise FullColumnError


def is_player_num(mtx , row, col, player_n):
    try:
        return mtx[row][col] == player_n
    except IndexError:
        return False


def vertical_win(mtx , row, col, player_n, slots):
    return all(is_player_num(mtx, row + idx, col, player_n) for idx in range(slots))


def horizontal_win(mtx , row, col, player_n, slots):
    filled = 1
    for idx in range(1, slots):
        if is_player_num(mtx , row, col + idx, player_n):
            filled += 1
        else:
            break

    for idx in range(1, slots):
        if is_player_num(mtx , row, col - idx, player_n):
            filled += 1
        else:
            break

    return filled >= slots


def diagonal_win(mtx , row, col, player_n, slots):
    filled = 1
    for idx in range(1, slots):
        if is_player_num(mtx , row + idx, col + idx, player_n):
            filled += 1
        else:
            break

    for idx in range(1, slots):
        if is_player_num(mtx , row - idx, col - idx, player_n):
            filled += 1
        else:
            break
    return filled >= slots



def opposite_diagonal_win(mtx , row, col, player_n, slots):
    filled = 1
    for idx in range(1, slots):
        if is_player_num(mtx , row - idx, col + idx, player_n):
            filled += 1
        else:
            break

    for idx in range(1, slots):
        if is_player_num(mtx , row + idx, col - idx, player_n):
            filled += 1
        else:
            break
    return filled >= slots



def is_winner(mtx , row, col, player_n, slots) -> bool:
    return (
        vertical_win(mtx , row, col, player_n, slots) or
        horizontal_win(mtx , row, col, player_n, slots) or
        diagonal_win(mtx , row, col, player_n, slots) or
        opposite_diagonal_win(mtx , row, col, player_n, slots)
    )


SLOTS = 4
row_count = 6
cols_count = 7

matrix = create_matrix(row_count, cols_count)

print_matrix(matrix)

player_num = 1
counter = 0

while True:
    try:
        column_num = int(input(f"Player {player_num}, please choose a column:")) - 1
        validate_column_choice(column_num, cols_count)
        r, c = place_player_choice(matrix, column_num, player_num)
        print_matrix(matrix)
    except ValueError:
        print("Please enter a valid integer!")
        continue
    except InvalidColumnError:
        print(f"Please enter a valid number between 1 and {cols_count}!")
        continue
    except FullColumnError:
        print("This column is full! Please choose another one!")
        continue

    if is_winner(matrix, r, c, player_num, SLOTS):
        print(f"The winner is player {player_num}!")
        break

    counter += 1
    if row_count * cols_count == counter:
        print("It's a draw!")
        break

    # player_num = 2 if player_num == 1 else 1
    if player_num < 3:
        player_num += 1
    else:
        player_num = 1