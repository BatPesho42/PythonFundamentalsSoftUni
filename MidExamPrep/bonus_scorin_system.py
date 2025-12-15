from math import ceil
students = int(input())
course_lectures = int(input())
additional_bonus = int(input())

max_bonus = 0
max_attendance = 0

for _ in range(students):
    student_attendances = int(input())

    if course_lectures == 0:
        total_bonus = 0
    else:
        total_bonus = student_attendances / course_lectures * (5 + additional_bonus)
    if total_bonus > max_bonus:
        max_bonus = total_bonus
        max_attendance = student_attendances

print(f"Max Bonus: {ceil(max_bonus)}.")
print(f"The student has attended {max_attendance} lectures.")