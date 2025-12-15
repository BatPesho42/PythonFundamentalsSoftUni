from functools import singledispatch

@singledispatch
def main(value):
    pass

@main.register(int)
def _(value: int):
    return value * 2


@main.register(float)
def _(value: float):
    return f"{value * 1.5:.2f}"

@main.register(str)
def _(value: str):
    return f"${value}$"


input_data_type = input()
value = input()
if input_data_type == "int":
    value = int(value)
elif input_data_type == "real":
    value = float(value)
print(main(value))