from collections import deque

kids = deque(input().split())
toss_interval = int(input())

while len(kids) > 1:
    kids.rotate(-(toss_interval - 1))
    loser = kids.popleft()
    print(f"Removed {loser}")

print(f"Last is {''.join(kids)}")
