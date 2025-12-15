nylon_price=1.5
paint_price=14.5
paint_thinner_price=5
bag = 0.4

nylon = int(input())
paint = int(input())
paint_thinner = int(input())
hours = int(input())

nylon += 2
paint += paint * 0.1

sum_material = ((nylon_price*nylon)  +
                (paint_price*paint) +
                (paint_thinner*paint_thinner_price) +
                (bag))

price_of_labor = sum_material * 0.3
labor = price_of_labor * hours

final_price = sum_material + labor
print(final_price)
print(sum_material)
print(labor)
print(nylon)



