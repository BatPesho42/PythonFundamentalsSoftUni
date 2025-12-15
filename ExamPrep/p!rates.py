town_dictionary = {}
command = input()
while command != "Sail":
    command = command.split("||")
    city, population, gold = command[0], int(command[1]), int(command[2])
    if city not in town_dictionary:
        town_dictionary[city] = {}
        town_dictionary[city]["population"] = population
        town_dictionary[city]["gold"] = gold
    else:
        town_dictionary[city]["population"] += population
        town_dictionary[city]["gold"] += gold

    command = input()

while True:
    command = input().split("=>")
    if command[0] == "End":
        break

    action= command[0]
    if action == "Plunder":
        town, people, gold = command[1], int(command[2]), int(command[3])
        if town in town_dictionary:
            town_dictionary[town]["population"] -= people
            town_dictionary[town]["gold"] -= gold
            print(f"{town} plundered! {gold} gold stolen, {people} citizens killed.")
            if town_dictionary[town]["population"] < 1 or town_dictionary[town]["gold"] < 1:
                del town_dictionary[town]
                print (f"{town} has been wiped off the map!")

    elif action == "Prosper":
        town, gold = command[1], int(command[2])
        if town in town_dictionary:
            if gold >= 0:
                town_dictionary[town]["gold"] += gold
                print(f"{gold} gold added to the city treasury. {town} now has {town_dictionary[town]['gold']} gold.")
            else:
                print(f"Gold added cannot be a negative number!" )

if town_dictionary:
    print(f"Ahoy, Captain! There are {len(town_dictionary)} wealthy settlements to go to:")
    for town, statistics in town_dictionary.items():
        print(f"{town} -> Population: {statistics['population']} citizens, Gold: {statistics['gold']} kg")
else:
    print("Ahoy, Captain! All targets have been plundered and destroyed!")