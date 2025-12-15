number_of_lines = int(input())
plants_dictionary = {}

for _ in range(number_of_lines):
    plant_info = input().split("<->")
    plant, rarity = plant_info[0], int(plant_info[1])
    plants_dictionary[plant] = {"rarity": rarity, "rating": []}


command = input()
while command != "Exhibition":
    command = command.split(": ")
    if command[0] == "Rate":
        plant, rating= command[1].split(" - ")
        rating = float(rating)
        if plant not in plants_dictionary:
            print("error")
        else:
            plants_dictionary[plant]['rating'].append(rating)

    elif command[0] == "Update":
        plant, new_rarity = command[1].split(" - ")
        if plant not in plants_dictionary:
            print("error")
        else:
            plants_dictionary[plant]["rarity"] = int(new_rarity)

    elif command[0] == "Reset":
        plant = command[1]
        if plant not in plants_dictionary:
            print("error")
        else:
            plants_dictionary[plant]["rating"] = []

    command = input()

print("Plants for the exhibition:")
for plant, ratings in plants_dictionary.items():
    if ratings['rating']:
        average_rating = sum(ratings['rating']) / len(ratings['rating'])
    else:
        average_rating = 0
    print(f"- {plant}; Rarity: {ratings['rarity']}; Rating: {average_rating:.2f}")