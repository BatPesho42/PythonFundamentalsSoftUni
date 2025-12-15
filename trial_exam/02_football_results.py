wins = 0
losses = 0
draws = 0

for _ in range (3):
    game = input()

    home_goals, away_goals = game.split(":")

    if home_goals > away_goals:
        wins += 1
    elif away_goals > home_goals:
        losses += 1
    else:
        draws += 1

print(f"Team won {wins} games.\n"
      f"Team lost {losses} games.\n"
      f"Drawn games: {draws}")