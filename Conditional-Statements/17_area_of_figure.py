import math
figure = str(input())

if figure == "square" :
    side = float(input())
    area = (side * side)

elif figure == "rectangle":
    side1 = float(input())
    side2 = float(input())
    area = side1 * side2

elif figure == "circle":
    radius = float(input())
    area = radius**2 * math.pi

elif figure == "triangle":
    base = float(input())
    side = float(input())
    area = 1/2 * base * side

print (f"{area:.3f}")