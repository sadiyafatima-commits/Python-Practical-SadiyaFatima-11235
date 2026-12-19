# oop Library Management Capstone
class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        return isbn.isdigit() and len(isbn) == 13


class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []
        self.fine = 0


class Library:
    loan_days = 14

    def __init__(self):
        self.books = []
        self.members = []
        self.logs = []

    @classmethod
    def default_loan_days(cls):
        return cls.loan_days

    def add_book(self, book):
        self.books.append(book)

    def add_member(self, member):
        self.members.append(member)

    def search_book(self, title):
        for book in self.books:
            if title.lower() in book.title.lower() or title.lower() in book.author.lower():
                print(book.title, "-", book.author)

    def issue_book(self, member, book):
        if not book.available:
            print("Book is not available")
        elif len(member.borrowed_books) >= 3:
            print("Borrowing limit reached")
        else:
            book.available = False
            member.borrowed_books.append(book)
            self.logs.append("Book issued: " + book.title)
            print("Book issued successfully")

    def return_book(self, member, book, late_days=0):
        if book in member.borrowed_books:
            member.borrowed_books.remove(book)
            book.available = True
            fine = max(0, late_days) * 5
            member.fine += fine
            self.logs.append("Book returned: " + book.title)
            print("Book returned successfully")
            print("Fine:", fine)
        else:
            print("This book was not borrowed by member")


library = Library()

b1 = Book("Python Programming", "John", "1234567890123")
b2 = Book("Java Basics", "James", "1234567890124")

m1 = Member("Ali")

library.add_book(b1)
library.add_book(b2)
library.add_member(m1)

print("Library Management System")
print("Loan Days:", library.default_loan_days())

print("\nSearch Book:")
library.search_book("Python")

print("\nIssue Book:")
library.issue_book(m1, b1)

print("\nReturn Book:")
library.return_book(m1, b1, 2)

print("\nTransaction Logs:")
for log in library.logs:
    print(log)

print("Total Fine:", m1.fine)