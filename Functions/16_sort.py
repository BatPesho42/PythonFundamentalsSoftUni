numbers_sequence = input()
numbers_as_integers = list(map(int, numbers_sequence.split()))

print(sorted(numbers_as_integers))
