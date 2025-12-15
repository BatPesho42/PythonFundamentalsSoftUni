import math
racket_price = float(input())
number_rackets = int(input())
trainers = int(input())

trainers_price = racket_price * 1/6

total_trainers = trainers_price * trainers

total_rackets = racket_price * number_rackets

equipment_price = (total_rackets + total_trainers) * 0.2

total_price = total_trainers + equipment_price + total_rackets



print(f"Price to be paid by Djokovic {math.floor(total_price / 8)}\n"
      f"Price to be paid by sponsors {math.ceil(7/8 * total_price)}")
