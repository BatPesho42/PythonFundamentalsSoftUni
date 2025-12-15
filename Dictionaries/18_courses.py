course_dictionary = {}
command = input()
while command != "end":
    command = command.split(" : ")
    course_name, student_name = command[0], command[1]
    if course_name not in course_dictionary:
        course_dictionary[course_name] = []
    course_dictionary[course_name].append(student_name)
    command = input()

for key, value in course_dictionary.items():
    print(f"{key}: {len(course_dictionary[key])}")
    for student in value:
        print(f"-- {student}")