days = int(input())
daily_plunder = int(input())
expected_plunder = float(input())
current_day = 0
current_plunder = 0

for day in range(days):
    current_day += 1
    current_plunder += daily_plunder
    if current_day % 3 == 0:
        current_plunder += daily_plunder * 0.5
    if current_day % 5 == 0:
        current_plunder *= 0.7

if expected_plunder <= current_plunder:
    print(f"Ahoy! {current_plunder:.2f} plunder gained.")
else:
    print(f"Collected only {(current_plunder / expected_plunder) * 100:.2f}% of the plunder.")