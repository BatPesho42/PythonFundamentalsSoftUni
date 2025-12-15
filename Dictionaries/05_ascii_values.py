characters = input().split(', ')

ascii_values = {character: ord(character) for character in characters}

print(ascii_values)