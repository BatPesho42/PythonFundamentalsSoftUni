clothes_stack = list(map(int, input().split()))
rack_size = int(input())

rack_counter = 0

while clothes_stack:
    rack_counter += 1
    current_rack = rack_size
    while clothes_stack and clothes_stack[-1] <= current_rack:
        current_rack -= clothes_stack.pop()

print(rack_counter)
