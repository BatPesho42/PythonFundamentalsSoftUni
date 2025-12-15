import re

pattern = r"\w"
participants = input().split(", ")
race_information = {}
command = input()
while command != "end of race":
    name = ""
    distance = 0

    match = re.findall(pattern, command)
    if match:
        for character in match:
            if character.isdigit():
                distance += int(character)
            elif character.isalpha():
                name += character

    if name in participants and name not in race_information:
        race_information[name] = distance
    elif name in participants and name in race_information:
        race_information[name] += distance

    command = input()

final_score = sorted(race_information.items(), key=lambda item: item[1], reverse=True)
position = 0
for racer in final_score:
    name = racer[0]
    position += 1
    if position == 1:
        print(f"1st place: {name}")
    elif position == 2:
        print(f"2nd place: {name}")
    elif position == 3:
        print(f"3rd place: {name}")
        break