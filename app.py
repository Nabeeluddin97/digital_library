import streamlit as st
from library import Book, Library

# Initialize library in session state
if 'library' not in st.session_state:
    st.session_state.library = Library()

library = st.session_state.library

st.title("📚 Digital Library Management System")

# Sidebar menu
menu = st.sidebar.selectbox("Menu", [
    "Add Book",
    "Search by Title",
    "Search by Author",
    "Borrow Book",
    "Return Book",
    "View All Books",
    "View Borrowed Books"
])

# ---------------- Add Book ----------------
if menu == "Add Book":
    st.subheader("Add a New Book")
    book_id = st.text_input("Book ID", key="add_id")
    title = st.text_input("Title", key="add_title")
    author = st.text_input("Author", key="add_author")
    total_copies = st.number_input("Total Copies", min_value=1, value=1, step=1, key="add_total")

    if st.button("Add Book", key="add_button"):
        if book_id and title and author:
            book = Book(book_id, title, author, total_copies)
            library.add_book(book)
            st.success(f"Book '{title}' added successfully!")
        else:
            st.error("Please fill all fields.")

# ---------------- Search by Title ----------------
elif menu == "Search by Title":
    st.subheader("Search Book by Title")
    search_title = st.text_input("Enter Title", key="search_title")
    if st.button("Search", key="search_title_button"):
        found = False
        for book in library.books.values():
            if search_title.lower() in book.title.lower():
                st.write(f"ID: {book.book_id}, Title: {book.title}, Author: {book.author}, "
                         f"Available Copies: {book.available_copies}/{book.total_copies}")
                found = True
        if not found:
            st.warning("No book found with that title.")

# ---------------- Search by Author ----------------
elif menu == "Search by Author":
    st.subheader("Search Book by Author")
    search_author = st.text_input("Enter Author", key="search_author")
    if st.button("Search", key="search_author_button"):
        found = False
        for book in library.books.values():
            if search_author.lower() in book.author.lower():
                st.write(f"ID: {book.book_id}, Title: {book.title}, Author: {book.author}, "
                         f"Available Copies: {book.available_copies}/{book.total_copies}")
                found = True
        if not found:
            st.warning("No book found by that author.")

# ---------------- Borrow Book ----------------
elif menu == "Borrow Book":
    st.subheader("Borrow a Book")
    user_name = st.text_input("Your Name", key="borrow_user")
    borrow_book_id = st.text_input("Book ID", key="borrow_id")
    if st.button("Borrow", key="borrow_button"):
        if borrow_book_id and user_name:
            if borrow_book_id in library.books:
                book = library.books[borrow_book_id]
                if book.borrow_book():
                    library.borrow_records.append({"user": user_name, "book_id": borrow_book_id})
                    st.success(f"{user_name} borrowed '{book.title}' successfully!")
                else:
                    st.warning("No available copies to borrow!")
            else:
                st.error("Book ID not found!")
        else:
            st.error("Please enter your name and book ID.")

# ---------------- Return Book ----------------
elif menu == "Return Book":
    st.subheader("Return a Book")
    user_name = st.text_input("Your Name", key="return_user")
    return_book_id = st.text_input("Book ID", key="return_id")
    if st.button("Return", key="return_button"):
        if return_book_id and user_name:
            found = False
            for record in library.borrow_records:
                if record["book_id"] == return_book_id and record["user"] == user_name:
                    book = library.books[return_book_id]
                    book.return_book()
                    library.borrow_records.remove(record)
                    st.success(f"{user_name} returned '{book.title}' successfully!")
                    found = True
                    break
            if not found:
                st.warning("No matching borrow record found!")
        else:
            st.error("Please enter your name and book ID.")

# ---------------- View All Books ----------------
elif menu == "View All Books":
    st.subheader("All Books in Library")
    if not library.books:
        st.info("No books in the library.")
    else:
        for book in library.books.values():
            st.write(f"ID: {book.book_id}, Title: {book.title}, Author: {book.author}, "
                     f"Available Copies: {book.available_copies}/{book.total_copies}")

# ---------------- View Borrowed Books ----------------
elif menu == "View Borrowed Books":
    st.subheader("Borrowed Books Records")
    if not library.borrow_records:
        st.info("No books are currently borrowed.")
    else:
        for record in library.borrow_records:
            book = library.books[record["book_id"]]
            st.write(f"User: {record['user']}, Book: {book.title} by {book.author}")
