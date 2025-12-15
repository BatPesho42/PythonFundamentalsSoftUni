command = input()
food_stores = {}
sold_goods = 0

while command != "Complete":
    command = command.split()
    action, quantity, food =command[0], int(command[1]), command[2]
    if action == "Receive":
        if quantity > 0:
            if food not in food_stores:
                food_stores[food] = {"quantity": 0}
            food_stores[food]["quantity"] += quantity

    elif action == "Sell":
        if food not in food_stores:
            print(f"You do not have any {food}.")

        elif food_stores[food]["quantity"] < quantity:
            amount_sold = food_stores[food]["quantity"]
            print(f"There aren't enough {food}. You sold the last {amount_sold} of them.")
            sold_goods += amount_sold
            del food_stores[food]
        else:
            food_stores[food]["quantity"] -= quantity
            sold_goods += quantity
            print(f"You sold {quantity} {food}.")
            if food_stores[food]["quantity"] <= 0:
                del food_stores[food]

    command = input()

for food, quantity in food_stores.items():
    print(f"{food}: {quantity['quantity']}")
print(f"All sold: {sold_goods} goods")