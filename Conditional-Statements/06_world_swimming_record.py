from math import floor
record = float(input())
distance = float(input())
seconds_per_meter = float(input())

time = distance * seconds_per_meter
resistance = (floor(distance /15))* 12.5
time += resistance

if time < record :
    print (f"Yes, he succeeded! The new world record is {time:.2f} seconds.")
else :
    print (f"No, he failed! He was {abs(record-time):.2f} seconds slower.")

