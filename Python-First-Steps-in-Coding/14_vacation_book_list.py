pages  =int(input())
pages_per_hour = int(input())
days = int(input())

number_of_hours_needed = (pages / pages_per_hour) / days

print(int(number_of_hours_needed))