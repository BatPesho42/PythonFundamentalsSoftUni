targets = list(map(int, input().split()))
current_target = 0
while True:
    command = input()
    if command == "End":
        break
    index = int(command)
    if 0 <= index < len(targets):
        if targets[index] != -1:
            current_target = targets[index]
            targets[index] = - 1
            for i in range(len(targets)):
                if targets[i] > current_target and targets[i] != -1:
                    targets[i] -= current_target
                    continue
                if targets[i] <= current_target and targets[i] != -1:
                    targets[i] += current_target
count = targets.count(-1)

print(f"Shot targets: {count} -> {' '.join(map(str, targets))}")