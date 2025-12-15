student_total = 0
standard_total = 0
kid_total = 0
tickets_total = 0

while True:
    movie = input()
    if movie == 'Finish':
        break

    seats = int(input())

    purchased_tickets = 0

    for _ in range(seats):

        ticket = input()

        if ticket == 'student':
            student_total += 1
            tickets_total += 1
            purchased_tickets += 1

        elif ticket == 'standard':
            standard_total += 1
            tickets_total += 1
            purchased_tickets += 1

        elif ticket == "kid":
            kid_total += 1
            tickets_total += 1
            purchased_tickets += 1

        else:
            break

    print(f"{movie} - {purchased_tickets / seats * 100:.2f}% full.")

print(f"Total tickets: {tickets_total}\n"
      f"{student_total / tickets_total * 100:.2f}% student tickets.\n"
      f"{standard_total / tickets_total * 100:.2f}% standard tickets.\n"
      f"{kid_total / tickets_total * 100:.2f}% kids tickets.")