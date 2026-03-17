from collections import deque


expression = input().split()
numbers = deque()

operators = {
    '+': lambda x, y: x + y,
    '-': lambda x, y: x - y,
    '*': lambda x, y: x * y,
    '/': lambda x, y: x // y
}

for ch in expression:
    if ch not in "+-*/":
        numbers.append(int(ch))
    else:
        while len(numbers) > 1:
            first = numbers.popleft()
            second = numbers.popleft()
            result = operators[ch](first, second)
            numbers.appendleft(result)


print(numbers[0])