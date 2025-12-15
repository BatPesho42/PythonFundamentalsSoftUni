number_of_lines = int(input())
keyword = input()
lst = []

for _ in range(number_of_lines):
    line = input()
    lst.append(line)

print(lst)

# for i in range (len(lst) - 1, -1, -1):
#     element = lst[i]
#     if keyword not in element:
#         lst.remove(element)
#
# print(lst)

filtered_lst = []
for course in lst:
    if keyword in course:
        filtered_lst.append(course)
print(filtered_lst)