from collections import deque

suggested_links = deque(map(int, input().split()))
featured_links = list(map(int, input().split()))
target_engagement_value = int(input())

final_feed = []

while suggested_links and featured_links:
    sl_elem = suggested_links.popleft()
    fl_elem = featured_links.pop()

    if sl_elem > fl_elem:
        remainder = sl_elem % fl_elem
        final_feed.append(-remainder)
        suggested_links.append(remainder * 2) if remainder != 0 else None

    elif sl_elem < fl_elem:
        remainder = fl_elem % sl_elem
        final_feed.append(remainder)
        featured_links.append(remainder * 2) if remainder != 0 else None

    elif sl_elem == fl_elem:
        final_feed.append(0)

print(f"Final Feed: {', '.join(map(str, final_feed))}")

total_eng_value = sum(final_feed)
if total_eng_value >= target_engagement_value:
    print(f"Goal achieved! Engagement Value: {total_eng_value}")
elif total_eng_value < target_engagement_value:
    print(f"Goal not achieved! Short by: {target_engagement_value-total_eng_value}")