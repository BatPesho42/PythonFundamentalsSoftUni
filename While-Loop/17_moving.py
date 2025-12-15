free_space = int(input()) * int(input()) * int(input())

boxes_total = 0
# moved_everything = False

# while free_space >= boxes_total:
#     boxes = input()
#
#     if boxes == "Done":
#         moved_everything = True
#         break
#
#     boxes_total += int(boxes)
#
# if moved_everything:
#     print(f"{free_space - boxes_total} Cubic meters left.")
# else:
#     print(f"No more free space! You need {boxes_total - free_space} Cubic meters more.")

for _ in range(free_space):
    boxes = input()

    if boxes == "Done":
        print(f"{free_space - boxes_total} Cubic meters left.")
        break

    boxes_total += int(boxes)

    if boxes_total > free_space:
        print(f"No more free space! You need {boxes_total - free_space} Cubic meters more.")
        break