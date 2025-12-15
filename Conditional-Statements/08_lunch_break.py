from math import ceil
name_of_series = str(input())
length_of_episode = int(input())
length_of_break=int(input())

lunch_time = length_of_break * 1/8
break_time = length_of_break * 1/4

remaining_time = length_of_break - (lunch_time + break_time)

if remaining_time >= length_of_episode:
    print(f"You have enough time to watch {name_of_series} and left with {ceil(remaining_time - length_of_episode)} minutes free time.")

else :
    print(f"You don't have enough time to watch {name_of_series}, you need {ceil(length_of_episode - remaining_time)} more minutes.")