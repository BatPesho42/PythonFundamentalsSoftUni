number_of_cars = int(input())
cars_dictionary = {}

for _ in range(number_of_cars):
    car_info = input().split("|")
    car, mileage, fuel = car_info[0], int(car_info[1]), int(car_info[2])
    cars_dictionary[car] = {"mileage": mileage, "fuel": fuel}

command = input()
while command != "Stop":
    command = command.split(" : ")
    car = command[1]
    if command[0] == "Drive":
        distance, fuel = map(int, command[2:])
        if fuel > cars_dictionary[car]["fuel"]:
            print("Not enough fuel to make that ride")
        else:
            cars_dictionary[car]["fuel"] -= fuel
            cars_dictionary[car]["mileage"] += distance
            print(f"{car} driven for {distance} kilometers. {fuel} liters of fuel consumed.")
            if cars_dictionary[car]["mileage"] >= 100000:
                print(f"Time to sell the {car}!")
                del cars_dictionary[car]

    elif command[0] == "Refuel":
        fuel = int(command[2])
        amount_refueled = fuel
        cars_dictionary[car]["fuel"] += fuel
        if cars_dictionary[car]["fuel"] > 75:
            amount_refueled = fuel - (cars_dictionary[car]["fuel"] - 75)
            cars_dictionary[car]["fuel"] = 75
        print(f"{car} refueled with {amount_refueled} liters")

    elif command[0] == "Revert":
        kilometers = int(command[2])
        amount_reverted = kilometers
        cars_dictionary[car]["mileage"] -= kilometers
        mileage_print = True
        if cars_dictionary[car]["mileage"] < 10000:
            amount_reverted = kilometers - (cars_dictionary[car]["mileage"] - 10000)
            cars_dictionary[car]["mileage"] = 10000
            mileage_print = False
        if mileage_print:
            print(f"{car} mileage decreased by {amount_reverted} kilometers")

    command = input()

for car, stats in cars_dictionary.items():
    print(f"{car} -> Mileage: {stats['mileage']} kms, Fuel in the tank: {stats['fuel']} lt.")