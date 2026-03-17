def boarding_passengers(capacity, *args):
    boarded = {}
    guests_waiting = False

    for passengers, program in args:
        if passengers <= capacity:
            if program not in boarded:
                boarded[program] = 0
            boarded[program] += passengers
            capacity -= passengers
        else:
            guests_waiting = True
            if capacity <= 0:
                break

    sorted_boarded = sorted(boarded.items(), key=lambda item: (-item[1], item[0]))
    final_string = "Boarding details by benefit plan:"
    for program, passengers in sorted_boarded:
        final_string += f"\n## {program}: {passengers} guests"
    if not guests_waiting:
        final_string += f"\nAll passengers are successfully boarded!"
    elif capacity <= 0:
        final_string += f"\nBoarding unsuccessful. Cruise ship at full capacity."
    else:
        final_string += f"\nPartial boarding completed. Available capacity: {capacity}."

    return final_string


print(boarding_passengers(150, (35, 'Diamond'), (55, 'Platinum'), (35, 'Gold'), (25, 'First Cruiser')))
print(boarding_passengers(100, (20, 'Diamond'), (15, 'Platinum'), (25, 'Gold'), (25, 'First Cruiser'), (15, 'Diamond'), (10, 'Gold')))
print(boarding_passengers(120, (30, 'Gold'), (20, 'Platinum'), (30, 'Diamond'), (10, 'First Cruiser'), (31, 'Platinum'), (20, 'Diamond')))
