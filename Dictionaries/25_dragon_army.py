from collections import OrderedDict

dragon_dictionary = OrderedDict()
number_of_dragons = int(input())
for _ in range(number_of_dragons):
    dragon_type, name, damage, health, armor = input().split()
    damage = int(damage) if damage != "null" else 45
    health = int(health) if health != "null" else 250
    armor = int(armor) if armor != "null" else 10

    if dragon_type not in dragon_dictionary:
        dragon_dictionary[dragon_type] = {}

    dragon_dictionary[dragon_type][name] = [damage, health, armor]

for dragon_type, dragon_stats in dragon_dictionary.items():
    total_damage = total_health = total_armor = 0
    count = len(dragon_stats)

    for stats in dragon_stats.values():
        total_damage += stats[0]
        total_health += stats[1]
        total_armor += stats[2]

    avg_damage = total_damage / count
    avg_health = total_health / count
    avg_armor = total_armor / count

    print(f"{dragon_type}::({avg_damage:.2f}/{avg_health:.2f}/{avg_armor:.2f})")

    for name in sorted(dragon_stats.keys()):
        damage, health, armor = dragon_stats[name]
        print(f"-{name} -> damage: {damage}, health: {health}, armor: {armor}")
