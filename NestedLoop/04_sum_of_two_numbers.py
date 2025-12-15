int_start = int(input())
int_end = int(input())
magic_num = int(input())

combinations = 0
is_found = False

for num_1 in range(int_start, int_end + 1):
    for num_2 in range(int_start, int_end + 1):
        combinations += 1
        if (num_1 + num_2 == magic_num):
            print(f"Combination N:{combinations} ({num_1} + {num_2} = {magic_num})")
            is_found = True
            break

    if is_found:
        break

if not is_found:
    print(f"{combinations} combinations - neither equals {magic_num}")