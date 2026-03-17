number_of_commands = int(input())

parking_lot = set()

for _ in range(number_of_commands):
    direction, number_plate = input().split(", ")
    if direction == "IN":
        parking_lot.add(number_plate)
    elif direction == "OUT":
        parking_lot.discard(number_plate)

if not parking_lot:
    print('Parking Lot is Empty')
else:
    for car in parking_lot:
        print(car)