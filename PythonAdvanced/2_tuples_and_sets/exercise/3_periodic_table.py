# n = int(input())
#
# elements = set()
#
# for _ in range(n):
#     for element in input().split():
#         elements.add(element)
#
# print(*elements, sep='\n')

#
# elements = set()
#
# for element in range(int(input())):
#     elements = elements.union(input().split())
#
# print(*elements, sep='\n')


# print(*{elem for _ in range(int(input())) for elem in input().split()}, sep='\n')


n = int(input())

elements = set()

for _ in range(n):
    elements.update(input().split())
print(*elements, sep='\n')