pens=5.80
markers=7.2
cleaner=1.2

number_of_pens = int(input())
number_of_markers = int(input())
liters_cleaner = int(input())
discount_percentage = int(input())/100

total = number_of_pens*pens+number_of_markers*markers+liters_cleaner*cleaner
discount =total*discount_percentage

needed_money = total-discount

print(needed_money)