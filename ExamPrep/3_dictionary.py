dictionary = {}
words_and_definitions = input().split(" | ")
for pair in words_and_definitions:
    word, definition = pair.split(": ")
    if word not in dictionary:
        dictionary[word] = [definition]
    else:
        dictionary[word].append(definition)

test_words = input().split(" | ")

command = input()
if command == "Test":
    for word in test_words:
        if word in dictionary.keys():
            print(f"{word}:")
            for current_word, definitions in dictionary.items():
                if word == current_word:
                    for definition in definitions:
                        print(f" -{definition}")

elif command == "Hand Over":
    final_words = [word for word in dictionary.keys()]
    print(" ".join(final_words))

