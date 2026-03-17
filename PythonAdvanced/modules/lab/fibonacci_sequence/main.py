from modules.lab.fibonacci_sequence.core import create_sequence, locate_num_sequence

command = input()
sequence = None

while command != "Stop":
    num = int(command.split()[-1])
    if command.startswith("Create"):
        sequence = create_sequence(num)
        print(*sequence)

    else:
        if sequence:
            print(locate_num_sequence(num, sequence))
        else:
            print("Please first initialize a sequence")

    command = input()