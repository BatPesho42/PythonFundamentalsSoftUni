exam_hour = int(input())
exam_minute = int(input())
hour_of_arrival = int(input())
minute_of_arrival = int(input())

total_minutes_exam = exam_hour * 60 + exam_minute
total_minutes_arrival = hour_of_arrival * 60 + minute_of_arrival

if total_minutes_exam >= total_minutes_arrival:
    if total_minutes_exam >= total_minutes_arrival and (total_minutes_exam - total_minutes_arrival) == 0:
        print(f"On time")

    elif total_minutes_exam > total_minutes_arrival and (total_minutes_exam - total_minutes_arrival) <= 30:
        print (f"On time")
        print (f"{total_minutes_exam - total_minutes_arrival:} minutes before the start")

    elif total_minutes_exam > total_minutes_arrival and (total_minutes_exam - total_minutes_arrival) >= 60:
        print (f"Early")
        print (f"{((total_minutes_exam - total_minutes_arrival) // 60)}:{((total_minutes_exam - total_minutes_arrival) % 60):02d} hours before the start")

    elif total_minutes_exam > total_minutes_arrival and (total_minutes_exam - total_minutes_arrival) > 30:
        print (f"Early")
        print (f"{total_minutes_exam - total_minutes_arrival:} minutes before the start")

elif total_minutes_exam < total_minutes_arrival:
    if total_minutes_exam < total_minutes_arrival and (total_minutes_arrival - total_minutes_exam) <= 59:
        print ("Late")
        print (f"{(total_minutes_arrival - total_minutes_exam)} minutes after the start")

    elif total_minutes_exam < total_minutes_arrival and (total_minutes_arrival - total_minutes_exam) > 59:
        print("Late")
        print(f"{((total_minutes_arrival - total_minutes_exam) // 60)}:{((total_minutes_arrival - total_minutes_exam) % 60):02d} hours after the start")