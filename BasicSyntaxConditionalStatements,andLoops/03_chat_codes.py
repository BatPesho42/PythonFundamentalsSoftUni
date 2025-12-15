n = int(input())

for i in range(n):
    n1 = int(input())
    if n1 == 88:
        print("Hello")
    elif n1 == 86:
        print("How are you?")
    elif n1 != 88 and n1 != 86 and n1 < 88:
        print("GREAT!")
    elif n1 > 88:
        print("Bye.")