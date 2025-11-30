library = []

def add_book():
    title = input("Enter book title: ")
    author = input("Enter book author: ")
    year = input("Enter year published: ")

    book = {
        "title": title,
        "author": author,
        "year": year
    }

    library.append(book)
    print("Book added successfully!\n")


def view_books():
    if not library:
        print("No books in the library.\n")
        return

    print("\n--- Library Books ---")
    for book in library:
        print(f"Title: {book['title']}, Author: {book['author']}, Year: {book['year']}")
    print()


def search_book():
    title = input("Enter the title of the book to search: ")
    found = False

    for book in library:
        if book["title"].lower() == title.lower():
            print(f"\nBook Found: {book}")
            found = True
            break

    if not found:
        print("\nBook not found.\n")


def remove_book():
    title = input("Enter the title of the book to remove: ")
    for book in library:
        if book["title"].lower() == title.lower():
            library.remove(book)
            print("Book removed successfully!\n")
            return

    print("Book not found.\n")


def main_menu():
    while True:
        print("""
--- Library Book Management System ---
1. Add Book
2. View Books
3. Search Book
4. Remove Book
5. Exit
""")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            search_book()
        elif choice == "4":
            remove_book()
        elif choice == "5":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Try again.\n")


main_menu()