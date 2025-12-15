def add(a, b):
    return a + b
def sub(a, b):
    return a - b
def mul(a, b):
    return a * b
def div(a, b):
    return a / b


def calculator():
    operator = input()
    a, b = int(input()), int(input())
    result = 0
    if operator == "add":
        result = add(a, b)
    elif operator == "subtract":
        result = sub(a, b)
    elif operator == "multiply":
        result = mul(a, b)
    elif operator == "divide":
        result = div(a, b)

    print(int(result))

calculator()
