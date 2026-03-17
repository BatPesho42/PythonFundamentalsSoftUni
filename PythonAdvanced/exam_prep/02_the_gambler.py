n = int(input())

board = []
gambler = []

for row in range(n):
    board.append(list(input()))
    for col in range(n):
        if board[row][col] == "G":
            gambler = [row, col]
            board[row][col] = "-"

moves = {
    "up": (-1, 0),
    "down": (1, 0),
    "left": (0, -1),
    "right": (0, 1)
}
money = 100

while money > 0:
    command = input()
    if command == "end":
        print(f"End of the game. Total amount: {money}$")
        break

    move = moves[command]
    row = gambler[0] + move[0]
    col = gambler[1] + move[1]

    if not (0 <= row < n and 0 <= col < n):
        money = 0
        print("Game over! You lost everything!")
        exit()

    gambler = [row, col]

    if board[row][col] == "W":
        money += 100
        board[row][col] = "-"

    elif board[row][col] == "P":
        money -= 200
        board[row][col] = "-"

    elif board[row][col] == "J":
        money += 100000
        print(f"You win the Jackpot!\nEnd of the game. Total amount: {money}$")
        break

else:
    print("Game over! You lost everything!")
    exit()

board[gambler[0]][gambler[1]] = "G"
for row in board:
    print("".join(row))