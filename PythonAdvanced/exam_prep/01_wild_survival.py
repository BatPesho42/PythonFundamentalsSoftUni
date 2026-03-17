from collections import deque

bees = deque(list(map(int, input().split())))
bee_eaters = list(map(int, input().split()))

while bees and bee_eaters:
    current_bees = bees.popleft()
    current_bee_eaters = bee_eaters.pop()

    while current_bees and current_bee_eaters:
        if current_bees >= 7 and current_bee_eaters > 0:
            current_bee_eaters -= 1
            current_bees -= 7

        if current_bees < 7 and current_bee_eaters > 0:
            current_bees = 0

    if current_bees:
        bees.append(current_bees)

    if current_bee_eaters:
        bee_eaters.append(current_bee_eaters)

print("The final battle is over!")
if not bees and not bee_eaters:
    print("But no one made it out alive!")

if bees:
    print(f"Bee groups left: {', '.join(map(str, bees))}")

if bee_eaters:
    print(f"Bee-eater groups left: {', '.join(map(str, bee_eaters))}")