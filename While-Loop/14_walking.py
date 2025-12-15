GOALS_STEPS_DAY = 10_000

sum_steps = 0

while sum_steps < GOALS_STEPS_DAY:
    command = input()

    if command == "Going home":
        sum_steps += int(input())
        break

    sum_steps += int(command)

if sum_steps >= GOALS_STEPS_DAY:
    print(f"Goal reached! Good job!\n{sum_steps - GOALS_STEPS_DAY} steps over the goal!" )
else:
    print(f"{GOALS_STEPS_DAY - sum_steps} more steps to reach goal.")