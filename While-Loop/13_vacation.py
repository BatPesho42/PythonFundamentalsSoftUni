money_needed = float(input())
balance = float(input())

days = 0
consecutive_days_spending = 0
is_enough = False
current_sum = 0

while consecutive_days_spending < 5 and is_enough == False:
    if balance < 0:
        balance = 0

    if money_needed <= balance:
        is_enough = True
        break

    action = input()
    current_sum = float(input())

    if action == "spend":
        days += 1
        consecutive_days_spending += 1
        balance -= current_sum

    elif action == "save":
        days += 1
        consecutive_days_spending = 0
        balance += current_sum

if consecutive_days_spending >= 5:
    print(f"You can't save the money.\n{days}")

if is_enough == True:
    print(f"You saved the money for {days} days.")