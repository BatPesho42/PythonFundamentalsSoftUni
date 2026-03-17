import tkinter as tk
from tkinter import messagebox


class InvalidColumnError(Exception):
    pass


class FullColumnError(Exception):
    pass


def create_matrix(rows, cols):
    return [[0 for _ in range(cols)] for _ in range(rows)]


def validate_column_choice(column, max_index):
    if not (0 <= column < max_index):
        raise InvalidColumnError


def place_player_choice(mtx, col, player_n):
    for row in range(len(mtx) - 1, -1, -1):
        if mtx[row][col] == 0:
            mtx[row][col] = player_n
            return row, col
    raise FullColumnError


def is_player_num(mtx, row, col, player_n):
    try:
        return mtx[row][col] == player_n
    except IndexError:
        return False


def vertical_win(mtx, row, col, player_n, slots):
    return all(is_player_num(mtx, row + idx, col, player_n) for idx in range(slots))


def horizontal_win(mtx, row, col, player_n, slots):
    filled = 1
    for idx in range(1, slots):
        if is_player_num(mtx, row, col + idx, player_n):
            filled += 1
        else:
            break

    for idx in range(1, slots):
        if is_player_num(mtx, row, col - idx, player_n):
            filled += 1
        else:
            break

    return filled >= slots


def diagonal_win(mtx, row, col, player_n, slots):
    filled = 1

    for idx in range(1, slots):
        if is_player_num(mtx, row + idx, col + idx, player_n):
            filled += 1
        else:
            break

    for idx in range(1, slots):
        if is_player_num(mtx, row - idx, col - idx, player_n):
            filled += 1
        else:
            break

    return filled >= slots


def opposite_diagonal_win(mtx, row, col, player_n, slots):
    filled = 1
    for idx in range(1, slots):
        if is_player_num(mtx, row - idx, col + idx, player_n):
            filled += 1
        else:
            break

    for idx in range(1, slots):
        if is_player_num(mtx, row + idx, col - idx, player_n):
            filled += 1
        else:
            break

    return filled >= slots


def is_winner(mtx, row, col, player_n, slots) -> bool:
    return (
            vertical_win(mtx, row, col, player_n, slots) or
            horizontal_win(mtx, row, col, player_n, slots) or
            diagonal_win(mtx, row, col, player_n, slots) or
            opposite_diagonal_win(mtx, row, col, player_n, slots)
    )


def update_ui(labels, row, col, player_num):
    color = "red" if player_num == 1 else "blue"
    labels[row][col].config(bg=color)


def reset_game(mtx, labels):
    for r in range(len(mtx)):
        for c in range(len(mtx[0])):
            mtx[r][c] = 0
            labels[r][c].config(bg="white")


def handle_column_click(mtx, labels, column_num, player_num, counter, rows, cols, slots):
    try:
        # validate_column_choice(column_num, cols - 1)
        row, column_num = place_player_choice(mtx, column_num, player_num)
        update_ui(labels, row, column_num, player_num)

        if is_winner(mtx, row, column_num, player_num, slots):
            messagebox.showinfo(title="Game over!", message=f"The winner is Player {player_num}")
            reset_game(mtx, labels)
            return 1, 0

        counter += 1
        if counter == rows * cols:
            messagebox.showinfo("Game Over!", "The game is a draw!")
            return 1, 0

        return 2 if player_num == 1 else 1, counter


    except FullColumnError:
        messagebox.showerror("Invalid move!", message="This column is full! Please select another!")

    return player_num, counter


def create_ui(root, rows, cols, slots_to_win):
    matrix = create_matrix(rows, cols)
    labels = [[tk.Label(root, text=" ", width=4, height=2, bg="white", relief="solid") for _ in range(cols)] for _ in
              range(rows)]
    for r in range(rows):
        for c in range(cols):
            labels[r][c].grid(row=r + 1, column=c)

    player_state = {"player_num": 1, "counter": 0}

    def on_click(column_num, p_state):
        p_state["player_num"], p_state["counter"] = handle_column_click(matrix, labels, column_num,
                                                                           player_state["player_num"],
                                                                           player_state["counter"], rows, cols,
                                                                           slots_to_win)

    buttons = [tk.Button(root, text="↓", width=4, height=2, bg="red",
                         command=lambda c_idx=col: on_click(c_idx, player_state))
               for col in range(cols)]
    for col, button in enumerate(buttons):
        button.grid(row=0, column=col)


def start_game():
    root = tk.Tk()
    root.title("Connect Four")

    rows, cols, slots_to_win = 6, 7, 4
    create_ui(root, rows, cols, slots_to_win)
    root.mainloop()


if __name__ == '__main__':
    start_game()