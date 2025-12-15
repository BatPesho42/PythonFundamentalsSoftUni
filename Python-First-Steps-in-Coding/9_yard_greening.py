square_meters = float(input())
price_per_square_meter=7.61
initial_price = price_per_square_meter * square_meters
discount=initial_price * 0.18
final_price = price_per_square_meter * square_meters-discount
print(f"The final price is: {final_price} lv." )
print(f"The discount is: {discount} lv.")

