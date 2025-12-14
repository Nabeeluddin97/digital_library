class Book:
    def __init__(self, book_id, title, author, total_copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.available_copies = total_copies

    def display_info(self):
        print(f"ID: {self.book_id}, Title: {self.title}, Author: {self.author}, "
              f"Available Copies: {self.available_copies}/{self.total_copies}")

    def borrow_book(self):
        if self.available_copies > 0:
            self.available_copies -= 1
            return True
        return False

    def return_book(self):
        if self.available_copies < self.total_copies:
            self.available_copies += 1
            return True
        return False


class Library:
    def __init__(self):
        self.books = {}           # book_id → Book object
        self.borrow_records = []  # list of {"user": name, "book_id": id}

    def add_book(self, book):
        if book.book_id in self.books:
            self.books[book.book_id].total_copies += book.total_copies
            self.books[book.book_id].available_copies += book.total_copies
            print("Existing book updated with more copies!")
        else:
            self.books[book.book_id] = book
            print("New book added successfully!")

    def search_by_title(self, title):
        found = False
        for book in self.books.values():
            if title.lower() in book.title.lower():
                book.display_info()
                found = True
        if not found:
            print("No book found with that title.")

    def search_by_author(self, author):
        found = False
        for book in self.books.values():
            if author.lower() in book.author.lower():
                book.display_info()
                found = True
        if not found:
            print("No book found by that author.")

    def borrow_book(self, book_id, user_name):
        if book_id in self.books:
            book = self.books[book_id]
            if book.borrow_book():
                self.borrow_records.append({"user": user_name, "book_id": book_id})
                print(f"{user_name} borrowed '{book.title}' successfully!")
            else:
                print("No available copies to borrow!")
        else:
            print("Book ID not found!")

    def return_book(self, book_id, user_name):
        for record in self.borrow_records:
            if record["book_id"] == book_id and record["user"] == user_name:
                if self.books[book_id].return_book():
                    self.borrow_records.remove(record)
                    print(f"{user_name} returned '{self.books[book_id].title}' successfully!")
                    return
        print("No matching borrow record found!")

    def view_all_books(self):
        if not self.books:
            print("No books in the library.")
        for book in self.books.values():
            book.display_info()

    def view_borrowed_books(self):
        if not self.borrow_records:
            print("No books are currently borrowed.")
        else:
            print("\n--- Borrowed Books Records ---")
            for record in self.borrow_records:
                book = self.books[record["book_id"]]
                print(f"User: {record['user']}, Book: {book.title} by {book.author}")
