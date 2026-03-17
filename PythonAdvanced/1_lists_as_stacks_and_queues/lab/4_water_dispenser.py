from collections import deque

water = int(input())
command = input()
queue = deque()
while command != "Start":
    queue.append(command)
    command = input()

command = input()
while command != "End":
    if command.isdigit():
        person_name = queue.popleft()
        if int(command)>water:
            print(f"{person_name} must wait")

        else:
            print(f"{person_name} got water" )
            water -= int(command)

    else:
        water += int(command.split()[1])

    command = input()

print(f"{water} liters left")