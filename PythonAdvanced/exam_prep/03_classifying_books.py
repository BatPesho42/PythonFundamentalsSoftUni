def classify_books(*args, **kwargs):
    fiction = []
    nonfiction = []
    fiction_dict = {}
    nonfiction_dict = {}

    for genre, book in args:
        if genre == "fiction":
            fiction.append(book)
        elif genre == "non_fiction":
            nonfiction.append(book)

    for num, book in kwargs.items():
        if book in fiction:
            fiction_dict.update({num: book})
        elif book in nonfiction:
            nonfiction_dict.update({num: book})

    final_string = ""
    if fiction_dict:
        final_string += f"Fiction Books:\n"
        for num, book in sorted(fiction_dict.items(), key=lambda item: item[0]):
            final_string += f"~~~{num}#{book}\n"

    if nonfiction_dict:
        final_string += f"Non-Fiction Books:\n"
        for num, book in sorted(nonfiction_dict.items(), key=lambda item: item[0], reverse=True):
            final_string += f"***{num}#{book}\n"

    return final_string.strip()


print(classify_books(
    ("fiction", "Brave New World"),
    ("non_fiction", "The Art of War"),
    NF3421NN="The Art of War",
    FF1234UU="Brave New World"
))
print(classify_books(
    ("non_fiction", "The Art of War"),
    ("fiction", "The Great Gatsby"),
    ("non_fiction", "A Brief History of Time"),
    ("fiction", "Brave New World"),
    FF1234HH="The Great Gatsby",
    NF3845UU="A Brief History of Time",
    NF3421NN="The Art of War",
    FF1234UU="Brave New World"
))
print(classify_books(
    ("fiction", "Brave New World"),
    ("fiction", "The Catcher in the Rye"),
    ("fiction", "1984"),
    FICCITRZZ="The Catcher in the Rye",
    FIC1984XX="1984",
    FICBNWYYY="Brave New World"
))
print(classify_books(
    ("non_fiction", "Sapiens"),
    ("non_fiction", "Homo Deus"),
    ("non_fiction", "The Selfish Gene"),
    NF123ABC="Sapiens",
    NF987XYZ="Homo Deus",
    NF456DEF="The Selfish Gene"
))