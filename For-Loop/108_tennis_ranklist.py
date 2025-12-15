from math import floor
W = 2000
F = 1200
SF = 720

tournament_count = int(input())
initial_points = int(input())

points = 0
wins = 0

for _ in range(tournament_count):
    result = input()
    if result == "W":
        points += W
        wins += 1

    elif result == "F":
        points += F

    elif result == "SF":
        points += SF

final_points = initial_points + points
average_points = points / tournament_count
percentage_of_wins = wins / tournament_count * 100

print(f"Final points: {final_points}")
print(f"Average points: {floor(average_points)}")
print(f"{percentage_of_wins:.2f}%")