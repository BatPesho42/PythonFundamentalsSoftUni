company_users_dictionary = {}

while True:
    command = input()
    if command == "End":
        break

    command = command.split(" -> ")
    company, user = command[0], command[1]
    if company not in company_users_dictionary:
        company_users_dictionary[company] = []
    if user in company_users_dictionary[company]:
            continue
    company_users_dictionary[company].append(user)

for company, users in company_users_dictionary.items():
    print(company)
    for user in users:
        print(f"-- {user}")