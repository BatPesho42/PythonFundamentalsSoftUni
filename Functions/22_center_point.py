from math import floor, sqrt


def closest(x_1:float, y_1:float, x_2:float, y_2:float) -> str:
    point_1 = sqrt(x_1 ** 2 + y_1 ** 2)
    point_2 = sqrt(x_2 ** 2 + y_2 ** 2)

    if point_1 < point_2:
        return f"({floor(x_1)}, {floor(y_1)})"
    return f"({floor(x_2)}, {floor(y_2)})"

x1 = float(input())
y1 = float(input())
x2 = float(input())
y2 = float(input())

print(closest(x1, y1, x2, y2))
