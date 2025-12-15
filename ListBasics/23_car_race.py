def time_keeper(time:list) -> float:
    racer_time = 0
    for current_time in time:
        racer_time += current_time
        if current_time == 0:
            racer_time *= 0.8
    return racer_time


def winner_check(racer_one:float, racer_two:float) -> str:
    if racer_one < racer_two:
        return f"The winner is left with total time: {racer_one:.1f}"
    return f"The winner is right with total time: {racer_two:.1f}"


numbers_sequence = input().split(" ")
left_racer = [int(n) for n in numbers_sequence[:len(numbers_sequence)//2]]
right_racer = [int(n) for n in numbers_sequence[:(len(numbers_sequence)//2):-1]]

left_time = time_keeper(left_racer)
right_time = time_keeper(right_racer)

print(winner_check(left_time, right_time))