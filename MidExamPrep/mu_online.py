dungeon = input().split('|')
health = 100
bitcoins = 0
best_room = 0
is_alive = True
for room in dungeon:
    current_room, value = room.split(' ')
    best_room += 1
    if current_room == "potion":
        health += int(value)
        if health > 100:
            value = -health + 100 + int(value)
            health = 100
        print(f"You healed for {value} hp.\nCurrent health: {health} hp.")
    elif current_room == "chest":
        bitcoins += int(value)
        print(f"You found {value} bitcoins.")
    else:
        health -= int(value)
        if health <= 0:
            print(f"You died! Killed by {current_room}.\nBest room: {best_room}")
            is_alive = False
            break
        else:
            print(f"You slayed {current_room}.")
if is_alive:
    print(f"You've made it!\nBitcoins: {bitcoins}\nHealth: {health}")