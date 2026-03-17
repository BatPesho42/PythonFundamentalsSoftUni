from collections import deque

strength = list(map(int, input().split()))
accuracy = deque(list(map(int, input().split())))

goals = 0

while strength and accuracy:
    current_strength = strength.pop()
    current_accuracy = accuracy.popleft()
    current_kick = current_accuracy + current_strength

    if current_kick == 100:
        goals += 1

    elif current_kick < 100:
        if current_strength < current_accuracy:
            accuracy.appendleft(current_accuracy)

        elif current_accuracy < current_strength:
            strength.append(current_strength)

        else:
            strength.append(current_strength + current_accuracy)

    elif current_kick > 100:
        strength.append(current_strength - 10)
        accuracy.append(current_accuracy)

if goals == 3:
    print("Paul scored a hat-trick!")
elif goals == 0:
    print("Paul failed to score a single goal.")
elif goals > 3:
    print("Paul performed remarkably well!")
elif 0 < goals < 3:
    print("Paul failed to make a hat-trick.")

if goals:
    print(f"Goals scored: {goals}")

if strength:
    print(f"Strength values left: {', '.join(map(str, strength))}")
if accuracy:
    print(f"Accuracy values left: {', '.join(map(str, accuracy))}")
