def softuni_students(*args, **kwargs):
    enrolled = {}
    invalid = []
    for id_num, name in args:
        if id_num in kwargs.keys():
            if kwargs[id_num] not in enrolled:
                enrolled[kwargs[id_num]] = []
            enrolled[kwargs[id_num]].append(name)
        else:
            invalid.append(name)

    final_string = ""
    valid_students = []

    for course, students in enrolled.items():
        for student in students:
            valid_students.append((student, course))

    valid_students.sort(key = lambda item: item[0])
    
    for student, course in valid_students:
        final_string += f"*** A student with the username {student} has successfully finished the course {course}!\n"

    if invalid:
        invalid.sort()
        final_string += f"!!! Invalid course students: {', '. join(invalid)}"
    return final_string.strip()


print(softuni_students(
    ('id_1', 'Kaloyan9905'),
    id_1='Python Web Framework',
))
print(softuni_students(
    ('id_7', 'Silvester1'),
    ('id_32', 'Katq21'),
    ('id_7', 'The programmer'),
    id_76='Spring Fundamentals',
    id_7='Spring Advanced',
))
print(softuni_students(
    ('id_22', 'Programmingkitten'),
    ('id_11', 'MitkoTheDark'),
    ('id_321', 'Bobosa253'),
    ('id_08', 'KrasimirAtanasov'),
    ('id_32', 'DaniBG'),
    id_321='HTML & CSS',
    id_22='Machine Learning',
    id_08='JS Advanced',
))
