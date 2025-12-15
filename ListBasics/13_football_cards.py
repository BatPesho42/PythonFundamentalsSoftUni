# card_sequence = list(set(input().split()))
#
# team_A_count = 11
# team_B_count = 11
#
# for player in card_sequence:
#     team, number = player.split("-")
#     number = int(number)
#     if number > 11 or number < 1:
#         continue
#     if team == 'A':
#         team_A_count -= 1
#     elif team == 'B':
#         team_B_count -= 1
#
# print(f"Team A - {team_A_count}; Team B - {team_B_count}")
# if team_A_count < 7 or team_B_count < 7:
#     print("Game was terminated")

team_a = ['A-1', 'A-2', 'A-3', 'A-4', 'A-5', 'A-6', 'A-7', 'A-8', 'A-9', 'A-10', 'A-11']
team_b = ['B-1', 'B-2', 'B-3', 'B-4', 'B-5', 'B-6', 'B-7', 'B-8', 'B-9', 'B-10', 'B-11']
game_was_terminated = False
players = input().split()

for player in players:
    if player in team_a:
        team_a.remove(player)
    elif player in team_b:
        team_b.remove(player)
    if len(team_a) < 7  or len(team_b) < 7:
        game_was_terminated = True
        break
print(f"Team A - {len(team_a)}; Team B - {len(team_b)}")
if game_was_terminated:
    print("Game was terminated")