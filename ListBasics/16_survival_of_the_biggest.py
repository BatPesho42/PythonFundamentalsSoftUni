list_of_integers = input().split()
count_of_numbers_to_remove=int(input())
numbers=[]

for number in list_of_integers:
    number_int = int(number)
    numbers.append(number_int)

for number in range (count_of_numbers_to_remove):
    smallest = min(numbers)
    numbers.remove(smallest)

new_string = []
for i in range (len(numbers)):
    new_string.append(str(numbers[i]))

print(", ".join(new_string))