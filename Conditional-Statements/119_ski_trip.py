ROOM_FOR_ONE_PERSON = 18.00
APARTMENT = 25.00
PRESIDENT_APARTMENT = 35.00

DISC_APARTMENT_LESS_THAN_10 = 0.3
DISC_APARTMENT_10_TO_15 = 0.35
DISC_APARTMENT_MORE_THAN_15 = 0.50
DISC_PRESIDENT_LESS_THAN_10 = 0.1
DISC_PRESIDENT_10_TO_15 = 0.15
DISC_PRESIDENT_MORE_THAN_15 = 0.20

POSITIVE_TIP = 0.25
NEGATIVE_DISC = 0.1

days = int(input())
days -= 1
type_of_room = input()
rating = input()

total = 0

if type_of_room == "apartment":
    total = APARTMENT * days
    if days < 10:
       total -= (APARTMENT * days) * DISC_APARTMENT_LESS_THAN_10

    elif 10 <= days <= 15:
        total -= (APARTMENT * days) * DISC_APARTMENT_10_TO_15

    else:
        total -= (APARTMENT * days) * DISC_APARTMENT_MORE_THAN_15

if type_of_room == "president apartment":
    total = PRESIDENT_APARTMENT * days
    if days < 10:
        total -= (PRESIDENT_APARTMENT * days) * DISC_PRESIDENT_LESS_THAN_10

    elif 10 <= days <= 15:
        total -= (PRESIDENT_APARTMENT * days) * DISC_PRESIDENT_10_TO_15

    else:
        total -= (PRESIDENT_APARTMENT * days) * DISC_PRESIDENT_MORE_THAN_15

if type_of_room == "room for one person":
    total = ROOM_FOR_ONE_PERSON * days


if rating == "positive":
    total += POSITIVE_TIP * total

else:
    total -= NEGATIVE_DISC * total


print(f"{total:.2f}")