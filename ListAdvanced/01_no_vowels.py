input_string = input()

vowelless_string = [ch for ch in input_string if ch.lower() not in ['a', 'e', 'i', 'o', 'u']]
print("".join(vowelless_string))