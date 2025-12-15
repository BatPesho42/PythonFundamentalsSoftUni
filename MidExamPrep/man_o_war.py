pirate_ship = list(map(int, input().split(">")))
warship = list(map(int, input().split(">")))
maximum_health = int(input())

while True:
    command = input().split()
    if command[0] == "Retire":
        print(f"Pirate ship status: {sum(pirate_ship)}\nWarship status: {sum(warship)}")
        break
    elif command[0] == "Status":
        status = [count for count in pirate_ship if count < maximum_health * 0.2]
        print(f"{len(status)} sections need repair.")

    elif command[0] == "Fire":
        index, damage = int(command[1]), int(command[2])
        if not (0 <= index < len(warship)):
            continue
        warship[index] -= damage
        if any(section <= 0 for section in warship):
            print("You won! The enemy ship has sunken.")
            break

    elif command[0] == "Defend":
        start_index, end_index, damage = int(command[1]), int(command[2]), int(command[3])
        if not (0 <= start_index <= end_index < len(pirate_ship)):
            continue
        attacked_section = [section - damage for section in pirate_ship[start_index:end_index + 1]]
        pirate_ship = pirate_ship[:start_index] + attacked_section + pirate_ship[end_index + 1:]
        if any(section <= 0 for section in pirate_ship):
            print("You lost! The pirate ship has sunken.")
            break

    elif command[0] == "Repair":
        index, health = int(command[1]), int(command[2])
        if not (0 <= index < len(pirate_ship)):
            continue
        pirate_ship[index] += health
        if pirate_ship[index] > maximum_health:
            pirate_ship[index] = maximum_health
