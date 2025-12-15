import re

sentence = input()
searcher_word = input()
pattern = fr"(?i)\b{searcher_word}\b"
matches = re.findall(pattern, sentence)
# pattern = fr"\b{searcher_word}\b"
# matches = re.findall(pattern, sentence, re.IGNORECASE)
print(len(matches))