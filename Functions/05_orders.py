def orders(order, quantity):
    if order == 'water':
        price = 1.00
    elif order == 'coffee':
        price = 1.50
    elif order == 'coke':
        price = 1.40
    elif order == 'snacks':
        price = 2.00
    return price * quantity

order = input()
quantity = int(input())

print(f"{orders(order, quantity):.2f}")