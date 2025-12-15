number_of_companions = int(input())
days = int(input())

coins = 0

for current_day in range(1, days + 1):
    if current_day % 10 == 0:
        number_of_companions -= 2

    if current_day % 15 == 0:
        number_of_companions += 5

    if current_day % 3 == 0:
        coins -= 3 * number_of_companions

    if current_day % 5 == 0:
        coins += number_of_companions * 20
        if current_day % 3 == 0:
            coins -= 2 * number_of_companions

    coins += 50
    coins -= 2 * number_of_companions

print(f"{number_of_companions} companions received {coins // number_of_companions} coins each.")