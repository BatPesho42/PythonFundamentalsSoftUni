def list_roman_emperors(*args, **kwargs):
    successful = []
    successful_dict={}
    unsuccessful_dict={}

    for emperor in args:
        if emperor[1]:
            successful.append(emperor[0])

    for emperor, years in kwargs.items():
        if emperor in successful:
            successful_dict[emperor] = years
        else:
            unsuccessful_dict[emperor] = years


    successful_str ="\nSuccessful emperors:\n" + '\n'.join((f"****{emperor}: {years}" for emperor, years in sorted(successful_dict.items(), key=lambda x:( -x[1], x[0])))) if successful_dict else ""
    unsuccessful_str ="\nUnsuccessful emperors:\n" + '\n'.join((f"****{emperor}: {years}" for emperor, years in sorted(unsuccessful_dict.items(), key=lambda x:( x[1], x[0])))) if unsuccessful_dict else ""
    return f"Total number of emperors: {len(successful_dict)+len(unsuccessful_dict)}{successful_str}{unsuccessful_str}"

print(list_roman_emperors(("Augustus", True), ("Nero", False), Augustus=40, Nero=14, ))
print(list_roman_emperors(("Augustus", True), ("Trajan", True), ("Nero", False), ("Caligula", False), ("Pertinax", False), ("Vespasian", True), Augustus=40, Trajan=19, Nero=14, Caligula=4, Pertinax=4, Vespasian=19,))
print(list_roman_emperors(("Augustus", True), ("Trajan", True), ("Claudius", True), Augustus=40, Trajan=19, Claudius=13,))