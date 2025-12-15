sequence = list(map(int, input().split()))
average = sum(sequence) / len(sequence)
greater_numbers = [num for num in sequence if num > average]
# greater_numbers.reverse()
greater_numbers.sort()
final_numbers = []
if len(greater_numbers) > 5:
    for i in range(5):
        final_numbers.append(greater_numbers.pop(-1))
else:
    for i in range(len(greater_numbers)):
        final_numbers.append(greater_numbers.pop(-1))

if not final_numbers:
    print("No")
else:
    print(*final_numbers)
