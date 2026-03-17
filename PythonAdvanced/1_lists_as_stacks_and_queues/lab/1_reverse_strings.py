txt = list(input())

for _ in range(len(txt)):
    print(txt.pop(), end="")

# stack = []
# for _ in range(len(txt)):
#     stack.append(txt.pop())
# print("".join(stack))