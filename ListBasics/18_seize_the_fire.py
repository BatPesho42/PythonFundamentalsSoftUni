input_string = input().split("#")
water = int(input())
total_fire = 0

print("Cells:")
for cell in input_string:
    type_of_fire, value = cell.split(" = ")
    value = int(value)
    if value > water:
        continue
    if type_of_fire == 'High' and 81 <= value <= 125:
        water -= value
        total_fire += value
        print(f" - {value}")
    elif type_of_fire == 'Medium' and 51 <= value <= 80:
        water -= value
        total_fire += value
        print(f" - {value}")
    elif type_of_fire == 'Low' and 1 <= value <= 50:
        water -= value
        total_fire += value
        print(f" - {value}")
effort = total_fire * 0.25
print(f"Effort: {effort:.2f}")
print(f"Total Fire: {total_fire}")