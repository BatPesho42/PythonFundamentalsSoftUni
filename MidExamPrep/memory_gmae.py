sequence = input().split()
moves = 0

while True:
    command = input().split()
    if command[0] == "end":
        if not sequence:
            print(f"You have won in {moves} turns!")
            break
        else:
            print(f"Sorry you lose :(")
            print(*sequence)
            break
    if not sequence:
        continue
    moves += 1
    if int(command[0]) == int(command[1]) or int(command[0]) >= len(sequence) or int(command[1]) >= len(sequence) or int(command[0]) < 0 or int(command[1]) < 0:
        print(f"Invalid input! Adding additional elements to the board")
        midpoint = len(sequence) // 2
        sequence = sequence[:midpoint] + 2*[f"-{moves}a"] + sequence[midpoint:]


    elif sequence[int(command[0])] == sequence[int(command[1])]:
        if int(command[1]) > int(command[0]):
            sequence.pop(int(command[1]))
            element = sequence.pop(int(command[0]))
        else:
            sequence.pop(int(command[0]))
            element = sequence.pop(int(command[1]))
        print(f"Congrats! You have found matching elements - {element}!")
    else:
        print(f"Try again!")
