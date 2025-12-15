book_list = input().split("&")

while True:
    command = input().split(" | ")
    if command[0] == "Done":
        print(", ".join(book_list))
        break
    book_name = command[1]
    if command[0] == "Add Book" and book_name not in book_list:
        book_list.insert(0, book_name)
    elif command[0] == "Take Book" and book_name in book_list:
        book_list.remove(book_name)
    elif command[0] == "Swap Books":
        book2 = command[2]
        if book_name in book_list and book2 in book_list:
            i1 = book_list.index(book_name)
            i2 = book_list.index(book2)
            book_list[i1], book_list[i2] = book_list[i2], book_list[i1]
    elif command[0] == "Insert Book" and book_name not in book_list:
        book_list.append(book_name)
    elif command[0] == "Check Book":
        index = int(command[1])
        if index < len(book_list):
            print(book_list[index])