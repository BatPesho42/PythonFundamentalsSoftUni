import re

piece_of_string = input()
pattern = r"(::|\*\*)([A-Z][a-z]{2,})\1"

matches = re.finditer(pattern, piece_of_string)
emojis_found = [match.group(0) for match in matches]


cool_threshold = 1
for char in piece_of_string:
    if char.isdigit():
        cool_threshold *= int(char)

print(f"Cool threshold: {cool_threshold}")
print(f"{len(emojis_found)} emojis found in the text. The cool ones are:")
for emoji in emojis_found:
    if sum(ord(char) for char in emoji[2:-2]) >= cool_threshold:
        print(emoji)