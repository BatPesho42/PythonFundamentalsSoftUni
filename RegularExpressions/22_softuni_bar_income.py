import re
command = input()
pattern = r"%([A-Z][a-z]*)%.*?<(\w+)>.*?\|(\d+)\|.*?(\d+(?:\.\d+)?)\$"
purchases = {}

while command != "end of shift":
    match = re.search(pattern, command)
    if match:
        customer = match.group(1)
        product = match.group(2)
        total_price = int(match.group(3)) * float(match.group(4))
        if customer not in purchases:
            purchases[customer] = {}
        if product not in purchases[customer]:
            purchases[customer][product] = 0
        purchases[customer][product] += total_price
        print(f"{customer}: {product} - {total_price:.2f}")

    command = input()

total_income = 0
for items in purchases.values():
    total_income += sum(items.values())
print(f"Total income: {total_income:.2f}")