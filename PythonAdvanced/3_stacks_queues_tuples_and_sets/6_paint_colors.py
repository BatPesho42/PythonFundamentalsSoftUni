from collections import deque


colors_string = deque(input().split())

main_colors = ['red', 'yellow', 'blue']
second_colors = {
    'orange': ['red', 'yellow'],
    'purple': ['red', 'blue'],
    'green': ['yellow', 'blue']
}

collected_colors = []

while colors_string:
    first_str = colors_string.popleft()
    second_str = colors_string.pop() if colors_string else ''

    for color in first_str + second_str, second_str + first_str:
        if color in main_colors or color in second_colors:
            collected_colors.append(color)
            break
    else:
        if len(first_str) > 1:
            colors_string.insert(len(colors_string) // 2, first_str[:-1])
        if len(second_str) > 1:
            colors_string.insert(len(colors_string) // 2, second_str[:-1])

for color in collected_colors:
    if color in second_colors:
        for element in second_colors[color]:
            if element not in collected_colors:
                collected_colors.remove(color)
                break


print(collected_colors)