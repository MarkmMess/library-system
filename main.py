from library import *
from models import Book, Finder
from utils import handler_errors


a = (   "1. Add a book\n"
        "2. Find a book by ISBN\n"
        "3. Delete a book by ISBN\n"
        "4. Get a book\n"
        "5. Return a book\n"
        "6. Show all books\n"
        "7. Find a book by author/year\n"
        "0. Exit\n"
        "Enter number: ")

library = Library()

@handler_errors
def add_book():
    isbn = input("ISBN: ")
    title = input("Title: ")
    author = input("Author: ")
    year = input("Year: ")
    library[isbn] = Book(isbn, title, author, year)
    print('Book added successfully')

@handler_errors
def find_book():
    isbn = input("ISBN: ")
    print(library[isbn])

@handler_errors
def delete_book():
    isbn = input("ISBN: ")
    del library[isbn]
    print('Book deleted successfully')

@handler_errors
def get_book():
    isbn = input("ISBN: ")
    book = library.borrow_book(isbn)
    print(f'You borrowed {book.title}')

@handler_errors
def return_book():
    isbn = input("ISBN: ")
    book = library.return_book(isbn)
    print(f'You returned {book.title}')

@handler_errors
def show_books():
    print(library)

@handler_errors
def find_by():
    author_year = input('Enter 1 if search by author and 2 if search by year: ')
    if author_year == '1':
        author = input("Enter author name: ")
        print(library.find_from(Finder(author=True, data=author)))
    if author_year == '2':
        year = input("Enter year: ")
        print(library.find_from(Finder(year=True, data=year)))

funcs = {
    1: add_book,
    2: find_book,
    3: delete_book,
    4: get_book,
    5: return_book,
    6: show_books,
    7: find_by,
}

while True:
    try:
        value = int((input(a)).strip())
        if value < 0 or value > 7:
            raise ValueError
    except ValueError:
        print("Enter a valid number from 0 to 7")
        continue

    if value == 0:
        break

    if value in funcs:
        funcs[value]()
