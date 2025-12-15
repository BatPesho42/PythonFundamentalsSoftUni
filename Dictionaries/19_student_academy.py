student_grade_dictionary = {}
pair_of_rows = int(input())

for student_and_grade in range(pair_of_rows):
    student = input()
    grade = float(input())
    if student not in student_grade_dictionary:
        student_grade_dictionary[student] = []
    student_grade_dictionary[student].append(grade)

for student, grades in student_grade_dictionary.items():
    for grade in grades:
        student_grade_dictionary[student] = sum(grades) / len(grades)

for student, grade in student_grade_dictionary.items():
    if grade >= 4.50:
        print(f"{student} -> {grade:.2f}")