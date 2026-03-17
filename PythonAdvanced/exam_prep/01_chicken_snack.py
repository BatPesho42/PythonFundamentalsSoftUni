from collections import deque


money = list(map(int, input().split()))
food_prices = deque(map(int, input().split()))

food_count = 0

while money and food_prices:
    current_sum = money.pop()
    current_price = food_prices.popleft()

    if current_sum == current_price:
        food_count += 1

    elif current_sum > current_price:
        food_count += 1
        if len(money) > 0:
            money[-1] += current_sum - current_price

if food_count >= 4:
    print(f"Gluttony of the day! Henry ate {food_count} foods.")
elif food_count == 1:
    print(f"Henry ate: 1 food.")
elif food_count == 0:
    print("Henry remained hungry. He will try next weekend again.")
else:
    print(f"Henry ate: {food_count} foods.")