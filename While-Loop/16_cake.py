cake = int(input()) * int(input())

is_left = False
count_slices = 0

while cake > count_slices:
    slice_size = input()

    if slice_size == "STOP":
        is_left = True
        break

    count_slices += int(slice_size)

if is_left:
    print(f"{cake-count_slices} pieces are left." )
else:
    print(f"No more cake left! You need {count_slices-cake} pieces more.")