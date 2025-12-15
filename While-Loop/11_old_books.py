book = input()
current_book = input()
checked_books = 0

while True:
    if current_book != book and current_book != "No More Books":
        checked_books += 1
        current_book = input()

    if current_book == book:
        print(f"You checked {checked_books} books and found it.")
        break

    if current_book == "No More Books":
        print(f"The book you search is not here!")
        print(f"You checked {checked_books} books.")
        break