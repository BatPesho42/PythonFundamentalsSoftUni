numbers_list = [int(num) for num in input().split()]
k_number = int(input())

killed_people = []
index = 0

while numbers_list:
    index = (index + k_number - 1) % len(numbers_list)
    killed_people.append(str(numbers_list.pop(index)))

print(f"[{','.join(killed_people)}]")
# while numbers_list:
    # for killed in numbers_list[(k_number % len(numbers_list) - 1)::k_number]:
    #     killed_people.append(killed)
    #     numbers_list.remove(killed)
