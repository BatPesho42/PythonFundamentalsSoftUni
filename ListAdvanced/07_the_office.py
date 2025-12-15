employees_happiness = list(map(int, input().split()))
improvement_factor = int(input())

factored_list = list(map(lambda x: x * improvement_factor, employees_happiness))

average_happiness = sum(factored_list) / len(factored_list)

happy_employees = list(filter(lambda x: x >= average_happiness, factored_list))

if len(happy_employees) / len(factored_list) >= 0.5:
    print(f"Score: {len(happy_employees)}/{len(factored_list)}. Employees are happy!")
else:
    print(f"Score: {len(happy_employees)}/{len(factored_list)}. Employees are not happy!")