import re

map_strings = input()
pattern = r"(=|\/)([A-Z][a-zA-Z]{2,})\1"

matches = re. findall(pattern, map_strings)
destinations = [match[1] for match in matches]

# matches = re.finditer(pattern, map_strings)
# destinations = [match.group(2) for match in matches]

travel_points = sum(len(destinations) for destinations in destinations)
print(f"Destinations: {', '.join(destinations)}")
print(f"Travel Points: {travel_points}")