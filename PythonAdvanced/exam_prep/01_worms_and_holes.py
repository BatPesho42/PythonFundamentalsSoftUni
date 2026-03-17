from collections import deque


worms = list(map(int, input().split()))
holes = deque(map(int, input().split()))

matches = 0
initial_worm_count = len(worms)

while worms and holes:
    current_worm = worms.pop()
    current_hole = holes.popleft()

    if current_worm == current_hole:
        matches += 1
    else:
        current_worm -= 3
        if current_worm > 0:
            worms.append(current_worm)

if matches:
    print(f"Matches: {matches}")
else:
    print("There are no matches.")

if not worms and matches == initial_worm_count:
    print("Every worm found a suitable hole!")
elif not worms:
    print("Worms left: none")
else:
    print(f"Worms left: {', '.join(map(str, worms))}")

if not holes:
    print("Holes left: none")
else:
    print(f"Holes left: {', '.join(map(str, holes))}")