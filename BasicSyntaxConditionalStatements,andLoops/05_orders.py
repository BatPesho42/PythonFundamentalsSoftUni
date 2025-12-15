orders = int(input())

total = 0

for order in range(orders):
    price = float(input())
    days = int(input())
    capsules = int(input())

    if not (31 >= days >= 1) or not (100 >= price >= 0.01) or not (2000 >= capsules >= 1):
        continue
    else:
        current_total = price * days * capsules
        total += current_total
        print(f"The price for the coffee is: ${current_total:.2f}")

print(f"Total: ${total:.2f}")