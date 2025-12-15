contest_dictionary = {}
submission_dictionary = {}

while True:
    command = input().split(":")
    if command[0] == "end of contests":
        break
    contest, password_for_contest = command[0], command[1]
    # if contest not in contest_dictionary:
    #     contest_dictionary[contest] = []
    # contest_dictionary[contest].append(password_for_contest)
    contest_dictionary[contest] = password_for_contest

while True:
    command = input().split("=>")
    if command[0] == "end of submissions":
        break
    contest, password_for_contest, username, points = command[0], command[1], command[2], int(command[3])
    # if contest in contest_dictionary:
    #     if contest not in submission_dictionary:
    #         if password_for_contest in contest_dictionary[contest]:
    #             if username not in submission_dictionary:
    #                 submission_dictionary[username] = {}
    #     if password_for_contest in contest_dictionary[contest]:
    #         if contest not in submission_dictionary[username]:
    #             submission_dictionary[username].update({contest: points})
    #         elif points > submission_dictionary[username][contest]:
    #             submission_dictionary[username][contest] = points
    #     if points > submission_dictionary[username][contest]:
    #         submission_dictionary[username][contest] = points
    if contest in contest_dictionary and password_for_contest == contest_dictionary[contest]:
        if username not in submission_dictionary:
            submission_dictionary[username] = {}
        if contest not in submission_dictionary[username]:
            submission_dictionary[username][contest] = points
        elif points > submission_dictionary[username][contest]:
            submission_dictionary[username][contest] = points

best_candidate = ""
best_score = 0
for username, contests in submission_dictionary.items():
    total_points = sum(contests.values())
    if total_points > best_score:
        best_candidate = username
        best_score = total_points

print(f"Best candidate is {best_candidate} with total {best_score} points.")
print("Ranking:")
for username, contests in sorted(submission_dictionary.items()):
    print(username)
    for contest, points in sorted(contests.items(), key=lambda item: item[1], reverse=True):
        print(f"#  {contest} -> {points}")