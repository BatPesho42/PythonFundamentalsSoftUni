unsatisfactory_grades = int(input())

average_score = 0
number_of_problems = 0
number_of_unsatisfactory_grades = 0
last_problem = ""
is_enough = False

while number_of_unsatisfactory_grades < unsatisfactory_grades:
    problem_name = input()

    if problem_name == "Enough":
        is_enough = True
        break

    grade = int(input())

    if grade <= 4:
        number_of_unsatisfactory_grades += 1

    average_score += grade
    number_of_problems += 1
    last_problem = problem_name

if is_enough == True:
    print(f"Average score: {average_score / number_of_problems:.2f}\nNumber of problems: {number_of_problems}\nLast problem: {last_problem}")
else:
    print(f"You need a break, {number_of_unsatisfactory_grades} poor grades.")