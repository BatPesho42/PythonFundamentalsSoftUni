challengers_dictionary = {}

while True:
    command = input()
    if command == "Season end":
        break
    elif "->" in command:
        player, position, skill = command.split(" -> ")
        skill = int(skill)
        if player not in challengers_dictionary:
            challengers_dictionary[player] = {position: skill}
        elif position not in challengers_dictionary[player]:
            challengers_dictionary[player][position] = skill
        elif skill > challengers_dictionary[player][position]:
            challengers_dictionary[player][position] = skill

    elif "vs" in command:
        player1, player2 = command.split(" vs ")
        if player1 not in challengers_dictionary or player2 not in challengers_dictionary:
            continue
        # loser = None
        for position, skill1 in challengers_dictionary[player1].items():
            if position in challengers_dictionary[player2]:
                skill2 = challengers_dictionary[player2][position]
                if skill1 > skill2:
                    del challengers_dictionary[player2]
                    break
                    # loser = player2
                elif skill1 < skill2:
                    del challengers_dictionary[player1]
                    break
                    # loser = player1
        # if loser:
        #     del challengers_dictionary[loser]

total_skill_dictionary = {}
for player, positions in challengers_dictionary.items():
    total_skill_dictionary[player] = sum(positions.values())

for player, total_skill in sorted(total_skill_dictionary.items(), key=lambda item: (-item[1], item[0])):
    print(f"{player}: {total_skill} skill")
    for position, skill in sorted(challengers_dictionary[player].items(), key=lambda item: (-item[1], item[0])):
        print(f"- {position} <::> {skill}")
#
# print(total_skill_dictionary)
# print(challengers_dictionary)
# {'Bush': {'Tank': 150}, 'Frank': {'Mid': 200, 'Support': 250, 'Tank': 250}, 'Peter': {'Adc': 400}}