MIN_POINTS = 1250.5

name_of_actor = input()
academy_points = float(input())
judges = int(input())

is_nominated = False

for _ in range(judges):
    judge_name = input()
    judge_points = float(input())

    academy_points += (len(judge_name) * judge_points / 2)

    if academy_points > MIN_POINTS:
        is_nominated = True
        break

if is_nominated == True:
    print(f"Congratulations, {name_of_actor} got a nominee for leading role with {academy_points:.1f}!")
else:
    print(f"Sorry, {name_of_actor} you need {MIN_POINTS-academy_points:.1f} more!")