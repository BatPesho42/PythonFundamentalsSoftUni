travel_route = input().split("||")
fuel = int(input())
ammunition = int(input())

for rout in travel_route:
    command = rout.split()
    action = command[0]
    if action == "Titan":
        print("You have reached Titan, all passengers are safe.")
        break
    value = int(command[1])
    if action == "Travel":
        if value <= fuel:
            fuel -= value
            print(f"The spaceship travelled {value} light-years.")
        else:
            print("Mission failed.")
            break
    elif action == "Enemy":
        if value <= ammunition:
            ammunition -= value
            print(f"An enemy with {value} armour is defeated.")
        elif value > ammunition:
            fuel -= value * 2
            if fuel <= 0:
                print("Mission failed.")
                break
            print(f"An enemy with {value} armour is outmaneuvered.")
    elif action == "Repair":
        fuel += value
        ammunition += value * 2
        print(f"Ammunitions added: {value * 2}.\nFuel added: {value}.")
    elif action == "Titan":
        print("You have reached Titan, all passengers are safe.")
        break