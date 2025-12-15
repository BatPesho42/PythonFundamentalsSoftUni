BROTHERS_CUT = 1

age = int(input())
washing_machine_price = float(input())
toy_price = int(input())

money_saved = 0
toys = 0
money_adage = 10

for age in range (1, age + 1):
    if age % 2 == 0:
        money_saved += money_adage - BROTHERS_CUT
        money_adage += 10
    else:
        toys += 1

money_saved += toys * toy_price

if money_saved >= washing_machine_price:
    print(f"Yes! {money_saved - washing_machine_price:.2f}")
else:
    print(f"No! {washing_machine_price-money_saved:.2f}")