import re
matches = []
pattern = "\d+"
line = input()
while line:
    current_string = re.findall(pattern, line)
    if current_string:
        matches+=current_string
    line = input()

print(" ".join(matches))