DECOR_COST = 0.1
CLOTHING_DISCOUNT = 0.1

budget = float(input())
statists = int(input())
cost_clothes_per_statist = float(input())

cost_of_decor = budget * DECOR_COST
cost_of_clothes = statists * cost_clothes_per_statist

if statists > 150:
    cost_of_clothes -= cost_of_clothes * CLOTHING_DISCOUNT

total_cost = cost_of_clothes + cost_of_decor

if total_cost > budget:
    print (f"Not enough money!")
    print (f"Wingard needs {total_cost - budget:.2f} leva more.")

else:
    print (f"Action!")
    print (f"Wingard starts filming with {budget - total_cost:.2f} leva left.")

