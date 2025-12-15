jury = int(input())

assessments = 0
grades = 0.0

while True:
    command = input()
    if command == "Finish":
        break

    current_assessment = 0

    for _ in range(jury):
        grade = float(input())
        assessments += 1
        grades += grade
        current_assessment += grade

    print(f"{command} - {(current_assessment / jury):.2f}.")

print(f"Student's final assessment is {(grades / assessments):.2f}.")
