def accommodate(*args, **kwargs):
    accommodations = {}
    unaccommodated = list(args)
    empty_rooms = dict(sorted(kwargs.items(), key=lambda x:(x[1], int(x[0].split("_")[1]))))
    for i, guests in enumerate(unaccommodated):
        for room, capacity in list(empty_rooms.items()):
            if capacity >= guests:
                accommodations[room] = guests
                del empty_rooms[room]
                unaccommodated[i] = 0
                break
    final_string = ""
    if accommodations:
        final_string += f"A total of {len(accommodations)} accommodations were completed!"
        for room, occupants in sorted(accommodations.items(), key=lambda x:int(x[0].split("_")[1])):
            room = room.split("_")
            final_string += f"\n<Room {room[1]} accommodates {occupants} guests>"
    else:
        final_string += "No accommodations were completed!"

    if any(unaccommodated):
        final_string += f"\nGuests with no accommodation: {sum(unaccommodated)}"

    if any(empty_rooms.values()):
        total_number_of_empty_rooms = 0
        for room, capacity in empty_rooms.items():
            if capacity != 0:
                total_number_of_empty_rooms += 1
        final_string += f"\nEmpty rooms: {total_number_of_empty_rooms}"

    return final_string


print(accommodate(5, 4, 2, room_305=6, room_410=5, room_204=2))
print(accommodate(10, 9, 8, room_307=6, room_802=5))
print(accommodate(1, 2, 4, 8, room_102=3, room_101=1, room_103=2))