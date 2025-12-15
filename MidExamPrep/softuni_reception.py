efficiency = [int(input()) for num in range(3)]
students_count = int(input())
total_efficiency = sum(efficiency)
current_hour = 0
while students_count > 0:
    current_hour += 1
    if current_hour % 4 == 0:
        current_hour += 1
    students_count -= total_efficiency
print(f"Time needed: {current_hour}h.")