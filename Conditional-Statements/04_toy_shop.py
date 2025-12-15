PRICE_OF_PUZZLE = 2.60
PRICE_OF_DOLL = 3
PRICE_OF_TEDDY = 4.10
PRICE_OF_MINION = 8.20
PRICE_OF_TRUCK = 2
DISCOUNT_TOYS = 0.25
RENT = 0.1

trip_price = float(input())
number_of_puzzles = int(input())
number_of_dolls = int(input())
number_of_teddys = int(input())
number_of_minions = int(input())
number_of_trucks = int(input())

total_price = ((number_of_puzzles * PRICE_OF_PUZZLE) +
               (number_of_dolls * PRICE_OF_DOLL) +
               (number_of_teddys * PRICE_OF_TEDDY) +
               (number_of_minions * PRICE_OF_MINION) +
               (number_of_trucks * PRICE_OF_TRUCK))
total_toys = number_of_puzzles + number_of_dolls + number_of_teddys + number_of_minions + number_of_trucks

if total_toys >= 50:
    total_price -= total_price * DISCOUNT_TOYS

total_price -= total_price * RENT

if total_price >= trip_price:
    print (f"Yes! {total_price-trip_price:.2f} lv left.")

else:
    print (f"Not enough money! {trip_price-total_price:.2f} lv needed.")