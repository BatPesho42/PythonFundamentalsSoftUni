minutes = int(input())
seconds = int(input())
length = float(input())
seconds_for_100_meters = int(input())

seconds += minutes * 60

attempt_time = (length / 100) * seconds_for_100_meters
attempt_time -= (length / 120) * 2.5

if attempt_time > seconds:
    print(f"No, Marin failed! He was {attempt_time - seconds:.3f} second slower.")
else:
    print(f"Marin Bangiev won an Olympic quota!\n"
          f"His time is {attempt_time:.3f}.")