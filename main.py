from library import Book, Library

def main():
    library = Library()

    while True:
        print("\n===== Digital Library System =====")
        print("1. Add Book")
        print("2. Search by Title")
        print("3. Search by Author")
        print("4. Borrow Book")
        print("5. Return Book")
        print("6. View All Books")
        print("7. View Borrowed Books")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            book_id = input("Enter Book ID: ")
            title = input("Enter Title: ")
            author = input("Enter Author: ")
            try:
                total_copies = int(input("Enter Number of Copies: "))
            except ValueError:
                print("Invalid number of copies!")
                continue
            book = Book(book_id, title, author, total_copies)
            library.add_book(book)

        elif choice == "2":
            title = input("Enter Title to Search: ")
            library.search_by_title(title)

        elif choice == "3":
            author = input("Enter Author to Search: ")
            library.search_by_author(author)

        elif choice == "4":
            book_id = input("Enter Book ID to Borrow: ")
            user_name = input("Enter Your Name: ")
            library.borrow_book(book_id, user_name)

        elif choice == "5":
            book_id = input("Enter Book ID to Return: ")
            user_name = input("Enter Your Name: ")
            library.return_book(book_id, user_name)

        elif choice == "6":
            library.view_all_books()

        elif choice == "7":
            library.view_borrowed_books()

        elif choice == "8":
            print("Exiting the system. Goodbye!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
