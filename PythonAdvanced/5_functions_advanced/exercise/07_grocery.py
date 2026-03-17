def grocery_store(**kwargs):
    receipt = sorted(kwargs.items(), key=lambda x: (-x[1], -len(x[0]), x[0]))

    # result = []
    # for key, value in receipt:
    #     result.append(f"{key}: {value}")
    #
    # return "\n".join(result)

    return "\n".join(f"{product}: {quantity}" for product, quantity in receipt)

print(grocery_store(
    bread=5,
    pasta=12,
    eggs=12,
))
print(grocery_store(
    bread=2,
    pasta=2,
    eggs=20,
    carrot=1,
))
