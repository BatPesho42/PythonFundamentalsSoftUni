meerkat = []

for _ in range (3):
    string = input()
    meerkat.append(string)

meerkat[0], meerkat[2] = meerkat[2], meerkat[0]

print(meerkat)