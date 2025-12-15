CHICKEN_MENU_PRICE = 10.35
FISH_MENU_PRICE = 12.40
VEGETARIAN_MENU_PRICE = 8.15
DELIVERY_PRICE = 2.5

number_chicken_menu = int(input())
number_fish_menu = int(input())
number_vegetarian_menu = int(input())

sum_menu= ((number_chicken_menu*CHICKEN_MENU_PRICE) +
           (number_fish_menu*FISH_MENU_PRICE) +
           (number_vegetarian_menu*VEGETARIAN_MENU_PRICE))
dessert_price = sum_menu * 0.2

total_price = sum_menu + dessert_price + DELIVERY_PRICE
print(total_price)
