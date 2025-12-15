# floors = int(input())
# rooms = int(input())
#
# type_of_rooms = ""
#
# for i in range(floors , 0, -1):
#
#     for j in range(rooms):
#         if i == floors:
#             type_of_rooms = "L"
#             print(f"{type_of_rooms}{i}{j}", end=" ")
#
#         elif i % 2 == 0:
#             type_of_rooms = "O"
#             print(f"{type_of_rooms}{i}{j}", end=" ")
#
#         elif i % 2 == 1:
#             type_of_rooms = "A"
#             print(f"{type_of_rooms}{i}{j}", end=" ")
#     print()

floors = int(input())
rooms = int(input())

type_of_rooms = ""

for i in range(floors , 0, -1):
    if i == floors:
        type_of_rooms = "L"

    elif i % 2 == 0:
        type_of_rooms = "O"

    elif i % 2 == 1:
        type_of_rooms = "A"


    for j in range(rooms):
        print(f"{type_of_rooms}{i}{j}" , end=" ")

    print()