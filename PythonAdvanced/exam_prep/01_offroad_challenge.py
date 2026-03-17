from collections import deque


initial_fuel = list(map(int, input().split()))
consumption_indexes = deque(map(int, input().split()))
needed_quantities = deque(map(int, input().split()))

current_altitude = 1
reached_altitudes = []
top_altitude = len(needed_quantities) + 1

while initial_fuel and consumption_indexes and needed_quantities:
    current_fuel = initial_fuel.pop()
    current_index = consumption_indexes.popleft()
    quantity_needed = needed_quantities.popleft()

    fuel = current_fuel - current_index

    if fuel < quantity_needed:
        print(f"John did not reach: Altitude {current_altitude}")
        if reached_altitudes:
            print(f"John failed to reach the top.\nReached altitudes: {', '.join(map(str, reached_altitudes))}")
            break
        break

    if fuel >= quantity_needed:
        print(f"John has reached: Altitude {current_altitude}")
        reached_altitudes.append(f"Altitude {current_altitude}")
        current_altitude += 1

if current_altitude == top_altitude:
    print("John has reached all the altitudes and managed to reach the top!")
elif not reached_altitudes:
    print("John failed to reach the top.\nJohn didn't reach any altitude.")