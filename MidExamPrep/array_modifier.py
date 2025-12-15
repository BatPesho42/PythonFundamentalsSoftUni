current_array = list(map(int, input().split()))

while True:
    command = input().split()
    if command[0] == "end":
        break
    elif command[0] == "decrease":
        current_array  = [num - 1 for num in current_array]
        continue

    index1, index2 = int(command[1]), int(command[2])

    if command[0] == "swap":
        current_array[index1], current_array[index2] = current_array[index2], current_array[index1]
    elif command[0] == "multiply":
        current_array[index1] *= current_array[index2]

print(", ".join(map(str, current_array)))