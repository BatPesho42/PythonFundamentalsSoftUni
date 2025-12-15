people_waiting = int(input())
current_state_of_the_lift = [int(lift) for lift in input().split()]
MAX_CAPACITY = 4

for i in range(len(current_state_of_the_lift)):
    free_space = MAX_CAPACITY - current_state_of_the_lift[i]
    if people_waiting >= free_space:
        current_state_of_the_lift[i] += free_space
        people_waiting -= free_space
    else:
        current_state_of_the_lift[i] += people_waiting
        people_waiting = 0
        break

if people_waiting > 0:
    print(f"There isn't enough space! {people_waiting} people in a queue!")
elif current_state_of_the_lift[-1] != 4:
    print(f"The lift has empty spots!")
print(*current_state_of_the_lift)