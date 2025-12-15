from collections import Counter

dwarf_dictionary = {}
dwarf_list  = []

while True:
    command = input()
    if command == "Once upon a time":
        break
    command = command.split(" <:> ")
    name, hat_color, physics = command[0], command[1], int(command[2])

    key = (name, hat_color)
    if key not in dwarf_dictionary:
        dwarf_dictionary[key] = physics
        dwarf_list.append(key)
    elif physics > dwarf_dictionary[key]:
        dwarf_dictionary[key] = physics

hat_counter = Counter(hat for _, hat in dwarf_dictionary.keys())

sorted_dwarfs = sorted(dwarf_list, key=lambda item: (-dwarf_dictionary[item], -hat_counter[item[1]]))

for name, hat in sorted_dwarfs:
    print(f"({hat}) {name} <-> {dwarf_dictionary[(name, hat)]}")



#
# dwarfs_dictionary = {}
#
# while True:
#     command = input()
#     if command == "Once upon a time":
#         break
#     command = command.split(" <:> ")
#     dwarf_name, dwarf_hat_color, dwarf_physics = command[0], command[1], int(command[2])
#     if dwarf_name not in dwarfs_dictionary:
#         dwarfs_dictionary[dwarf_name] = {}
#     dwarfs_dictionary[dwarf_name].update({dwarf_hat_color:dwarf_physics})
#     # if dwarf_name in dwarfs_dictionary and dwarf_hat_color in dwarfs_dictionary[dwarf_name] and dwarf_physics > dwarfs_dictionary[dwarf_name][dwarf_hat_color]:
#     #     dwarfs_dictionary[dwarf_name][dwarf_hat_color] = dwarf_physics
#     if dwarf_hat_color not in dwarfs_dictionary[dwarf_name] or dwarf_physics > dwarfs_dictionary[dwarf_name][dwarf_hat_color]:
#         dwarfs_dictionary[dwarf_name][dwarf_hat_color] = dwarf_physics
#
# dwarf_data = [
#     (name, hat_color, physics)
#     for name,hats in dwarfs_dictionary.items()
#     for hat_color, physics in hats.items()
# ]
# hat_counter = Counter(
#     hat_color
#     for hats in dwarfs_dictionary.values()
#     for hat_color in hats
# )
# for name, hat_color, physics in sorted(dwarf_data, key=lambda item: (-item[2], -hat_counter[item[1]])):
#     print(f"({hat_color}) {name} <-> {physics}")