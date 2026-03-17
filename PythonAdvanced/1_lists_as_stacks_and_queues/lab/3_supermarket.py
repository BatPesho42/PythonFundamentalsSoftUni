from collections import deque
queue = deque()
command = input()
while command != "End":

    if command == "Paid":
        for _ in range(len(queue)):
            print(queue.popleft())

    elif command not in queue:
        queue.append(command)

    command = input()

print(f"{len(queue)} people remaining.")