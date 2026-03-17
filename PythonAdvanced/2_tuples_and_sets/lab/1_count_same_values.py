numbers = tuple([float(elem) for elem in input().split()])

data = {}

for elem in numbers:
    if elem not in data:
        data[elem] = numbers.count(elem)

for key, value in data.items():
    print(f"{key:.1f} - {value} times")