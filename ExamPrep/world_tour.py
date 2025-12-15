stops = input()
command = input()
while command != 'Travel':
    command = command.split(":")

    action = command[0]
    if action == "Add Stop":
        index, destination = int(command[1]), command[2]
        if index <= len(stops):
            stops = stops[:index] + destination + stops[index:]
        print(stops)

    elif action == "Remove Stop":
        start_index, end_index = map(int, command[1:])
        if 0 <= start_index <= end_index < len(stops):
            stops = stops[:start_index] + stops[end_index+1:]
        print(stops)

    elif action == "Switch":
        old_string, new_string = command[1:]
        if old_string in stops:
            stops = stops.replace(old_string, new_string)
        print(stops)
    command = input()
print(f"Ready for world tour! Planned stops: {stops}")