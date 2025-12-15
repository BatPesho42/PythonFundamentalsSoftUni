students_list = {}

while True:
    command = input().split(":")
    if len(command) == 1:
        course = command[0].replace("_", " ")
        for current_course, student_credentials in students_list.items():
            if course in current_course:
                for name, student_id in student_credentials.items():
                    print(f"{name} - {student_id}")
        break

    name, student_id, course = command[0], command[1], command[2]

    if course in students_list:
        students_list[course].update({name: student_id})
    else:
        students_list[course] = {name: student_id}