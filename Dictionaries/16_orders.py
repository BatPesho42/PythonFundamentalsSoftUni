quantity_dictionary = {}
price_dictionary = {}
command = input()
while command != "buy":
    command = command.split()
    product, price, quantity = command[0], float(command[1]), int(command[2])
    if product not in quantity_dictionary:
        quantity_dictionary[product] = 0
    quantity_dictionary[product] += quantity
    price_dictionary[product] = price
    command = input()
final_dictionary = {product: quantity_dictionary[product] * price_dictionary[product] for product in quantity_dictionary}
for key, value in final_dictionary.items():
    print(f"{key} -> {value:.2f}")