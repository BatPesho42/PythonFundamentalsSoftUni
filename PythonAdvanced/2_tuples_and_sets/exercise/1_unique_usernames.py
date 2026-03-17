# number_of_usernames = int(input())
# usernames = set()
#
# for _ in range(number_of_usernames):
#     username = input()
#     usernames.add(username)
#
# for username in usernames:
#     print(username)



names = set()

for _ in range(int(input())):
    names.add(input())

print(*names, sep='\n')
# print('\n'.join(sorted(names)))


