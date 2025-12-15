todo_list = []
while True:
    command = input()
    if command == 'End':
        break
    todo_list.append(command)
todo_list.sort(key=lambda x: int(x.split("-")[0]))
todo_list_final = [element.split("-")[1] for element in todo_list]
print(todo_list_final)
#     current_command = command.split('-')
#     task_order = int(current_command[0]) - 1
#     task = current_command[1]
#     todo_list.pop(task_order)
#     todo_list.insert(task_order, task)
# todo_list_ordered = [element for element in todo_list if element != 0]
# print(todo_list_ordered)
