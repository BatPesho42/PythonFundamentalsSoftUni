odd_set = set()
even_set = set()

for row in range(1, int(input()) + 1):
    name = input()
    name_value = sum(ord(char) for char in name) // row

    if name_value % 2 == 0:
        even_set.add(name_value)
    else:
        odd_set.add(name_value)

if sum(odd_set) == sum(even_set):
    union = odd_set | even_set
    print(', '.join(str(x) for x in union))
elif sum(odd_set) > sum(even_set):
    print(', '.join(str(x) for x in odd_set - even_set))
else:
    print(', '.join(str(x) for x in odd_set ^ even_set))