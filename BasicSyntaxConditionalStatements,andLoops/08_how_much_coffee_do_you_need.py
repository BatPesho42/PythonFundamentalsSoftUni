coffee_needed = 0

while True:
    command = input()
    # if command == "coding":
    #     coffee_needed += 1
    # elif command == "CODING":
    #     coffee_needed += 2
    #
    # if command == "dog" or command == "cat":
    #     coffee_needed += 1
    # elif command == "DOG" or command == "CAT":
    #     coffee_needed += 2
    #
    # if command == "movie":
    #     coffee_needed += 1
    # elif command == "MOVIE":
    #     coffee_needed += 2

    if command in ["coding", "dog" , "cat", "movie"]:
        coffee_needed += 1
    elif command in ["CODING", "DOG", "CAT", "MOVIE"]:
        coffee_needed += 2

    if command == "END":
        break

if coffee_needed > 5:
    print("You need extra sleep")
else:
    print(coffee_needed)
