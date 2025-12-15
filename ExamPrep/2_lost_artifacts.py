import re
artifact_names = input()
pattern = r"[*|^]+([A-Za-z\s]{6,})[*|^]+[^a-z^0-9]*[+]+([-]?\d+\.\d+,[-]?\d+\.\d+)[+]*"
matches = re.findall(pattern, artifact_names)

if matches:
    for match in matches:
        artifact_name = match[0]
        coordinates = match[1]
        print(f"Found {artifact_name} at coordinates {coordinates}.")
else:
    print("No valid artifacts found.")