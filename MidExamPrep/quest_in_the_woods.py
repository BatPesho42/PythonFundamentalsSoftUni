days_of_adventure = int(input())
number_of_adventurers = int(input())
group_energy = float(input())
water_per_day = float(input()) * number_of_adventurers
food_per_day = float(input()) * number_of_adventurers

total_water = water_per_day * days_of_adventure
total_food = food_per_day * days_of_adventure

for day in range(1, days_of_adventure + 1):
    energy_loss = float(input())
    group_energy -= energy_loss
    if group_energy <= 0:
        print(f"You will run out of energy. You will be left with {total_food:.2f} food and {total_water:.2f} water.")
        break
    if day % 2 == 0:
        group_energy *= 1.05
        total_water *= 0.7
    if day % 3 == 0:
        group_energy *= 1.1
        total_food  -= total_food / number_of_adventurers

if group_energy > 0:
    print(f"You are ready for the quest. You will be left with {group_energy:.2f} energy!")