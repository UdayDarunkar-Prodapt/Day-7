class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True


class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []

    def borrow_book(self, book):
        if book.available:
            book.available = False
            self.borrowed_books.append(book)
            print(f"Member {self.name} borrowed '{book.title}'.")
        else:
            print(f"Book '{book.title}' is currently not available.")


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def display_books(self):
        print("\nDisplay all books:")
        for book in self.books:
            status = "Available" if book.available else "Borrowed"
            print(f"Title: {book.title}, Author: {book.author}, Status: {status}")


library = Library()

book1 = Book("Python Basics", "Alice")
book2 = Book("Learning OOP", "Bob")
book3 = Book("Aadvanced Javascript", "Uday")

library.add_book(book1)
library.add_book(book2)
library.add_book(book3)

member = Member("Alice")

print("Borrowing a book successfully:\n")
member.borrow_book(book3)

print("\nTrying to borrow an unavailable book:\n")
member.borrow_book(book1)

library.display_books()
