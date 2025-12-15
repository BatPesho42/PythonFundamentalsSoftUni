judge_dictionary = {}

while True:
    command = input().split(" -> ")
    if command[0] == "no more time":
        break
    username, contest, points = command[0], command[1], int(command[2])
    if contest not in judge_dictionary:
        judge_dictionary[contest] = {}
    if username not in judge_dictionary[contest]:
        judge_dictionary[contest][username] = points
    elif points > judge_dictionary[contest][username]:
        judge_dictionary[contest][username] = points

for contest_name, usernames in judge_dictionary.items():
    print(f"{contest_name}: {len(usernames)} participants")
    current_number = 0
    for username, points in sorted(usernames.items(), key=lambda item: (-item[1], item[0])):
        current_number += 1
        print(f"{current_number}. {username} <::> {points}")

print("Individual standings:")
individual_standings = {}
current_number = 0
for contest, users in judge_dictionary.items():
    for username, points in users.items():
        if username not in individual_standings:
            individual_standings[username] = points
        else:
            individual_standings[username] += points
for username, points in sorted(individual_standings.items(), key=lambda item: (-item[1], item[0])):
    current_number += 1
    print(f"{current_number}. {username} -> {points}")

    #{'Algo': {'George': 300, 'Peter': 400, 'Simo': 200}, 'DS': {'Mariya': 600, 'Peter': 150}}
