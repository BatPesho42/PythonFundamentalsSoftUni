from collections import deque


contestants = deque(int(x) for x in input().split() if int(x) > 0)
pies = [int(x) for x in input().split() if int(x) > 0]

while contestants and pies:
    current_contestant = contestants.popleft()
    current_pie = pies.pop()

    if current_contestant > current_pie:
        contestants.appendleft(current_contestant - current_pie)

    elif current_contestant < current_pie:
        current_pie -= current_contestant
        if current_pie == 1 and pies:
                pies[-1] += 1
        else:
            pies.append(current_pie)



if contestants and not pies:
    print(f"We will have to wait for more pies to be baked!\nContestants left: {', '.join(map(str, contestants))}")
elif not contestants and pies:
    print(f"Our contestants need to rest!\nPies left: {', '.join(map(str, pies))}")
else:
    print("We have a champion!")