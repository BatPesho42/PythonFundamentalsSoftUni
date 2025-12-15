a = int(input())
b = int(input())

print(f"Before:\n"
      f"a = {a}\n"
      f"b = {b}")

temp = a
a = b
b = temp

print(f"After:\n"
      f"a = {a}\n"
      f"b = {b}")