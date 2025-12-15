import re
text_string = input()
pattern = r"(\||#)([a-z\ ]+)\1([0-9]{2}\/[0-9]{2}\/[0-9]{2})\1([0-9]{1,5})\1"
matches = re.findall(pattern, text_string, flags=re.IGNORECASE)

total_calories = sum([int(match[3]) for match in matches])
days = total_calories // 2000

print(f"You have food to last you for: {days} days!")
for match in matches:
    print(f"Item: {match[1]}, Best before: {match[2]}, Nutrition: {match[3]}")