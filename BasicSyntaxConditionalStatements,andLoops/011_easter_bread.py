budget = float(input())
price_of_1kg_flour = float(input())
price_of_eggs = price_of_1kg_flour * 0.75
price_of_milk = (price_of_1kg_flour * 1.25) / 4
total_price = price_of_eggs + price_of_milk +price_of_1kg_flour

current_bread_count = 0
colored_eggs = 0

while budget > total_price:
    current_bread_count += 1
    colored_eggs += 3
    if current_bread_count % 3 == 0:
        colored_eggs -= (current_bread_count - 2)
    budget -= total_price

print(f"You made {current_bread_count} loaves of Easter bread! Now you have {colored_eggs} eggs and {budget:.2f}BGN left.")