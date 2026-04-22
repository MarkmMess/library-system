from models import Book

import sqlite3

def init_db():
    conn = sqlite3.connect('books.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS books (isbn, title, author, year, available)''')
    conn.commit()
    conn.close()

def save_book(book: Book):
    conn = sqlite3.connect('books.db')
    c = conn.cursor()
    stmt = '''INSERT INTO books values (?, ?, ?, ?, ?)'''
    params = (book.isbn, book.title, book.author, book.year, book.available)
    c.execute(stmt, params)
    conn.commit()
    conn.close()

def get_all_books():
    conn = sqlite3.connect('books.db')
    c = conn.cursor()
    c.execute('SELECT * FROM books')
    books = c.fetchall()
    conn.close()
    d = {book[0]: Book(isbn = book[0],
                   title = book[1],
                   author = book[2],
                   year = book[3],
                   available = bool(book[4]))
         for book in list(books)}
    print(d)
    return d

def update_book_status(isbn, available):
    conn = sqlite3.connect('books.db')
    c = conn.cursor()
    c.execute("UPDATE books SET available = ? WHERE isbn = ?", (available, isbn))
    conn.commit()
    conn.close()

def delete_book(isbn):
    conn = sqlite3.connect('books.db')
    c = conn.cursor()
    c.execute("DELETE FROM books WHERE isbn = ?", (isbn,))
    conn.commit()
    conn.close()
