from database import *
from models import *

not_found = ValueError('book not found')

class Library:
    def __init__(self):
        init_db()
        self.books = {}
        self._load_books_from_db()

    def _load_books_from_db(self):
        self.books = get_all_books()

    def __setitem__(self, isbn, book: Book):
        if isbn not in self.books:
            self.books[isbn] = book
            save_book(book)
        else:
            raise ValueError('Book already exists')

    def __getitem__(self, isbn):
        if isbn in self.books:
            copy_books = self.books.copy()
            return copy_books[isbn]
        else:
            raise not_found

    def __delitem__(self, isbn):
        if isbn in self.books:
            del self.books[isbn]
            delete_book(isbn)
        else:
            raise not_found

    def __len__(self):
        return len(self.books)

    def borrow_book(self, isbn):
        if isbn not in self.books:
            raise not_found
        if self.books[isbn].available:
            self.books[isbn].available = False
            update_book_status(isbn, self.books[isbn].available)
            return self.books[isbn]
        else:
            raise ValueError('book unavailable')

    def return_book(self, isbn):
        if isbn not in self.books:
            raise not_found
        if self.books[isbn].available:
            return self.books[isbn]
        else:
            self.books[isbn].available = True
            update_book_status(isbn, self.books[isbn].available)
            return self.books[isbn]

    def find_from(self, find: Finder):
        result = []
        if find.author:
            for isbn in self.books:
                if self.books[isbn].author == find.data:
                    result.append(isbn)
        elif find.year:
            for isbn in self.books:
                if self.books[isbn].year == find.data:
                    result.append(isbn)
        if result:
            return result
        else:
            raise ValueError('book not found')

    def __str__(self):
        if not self.books:
            return 'No books in library'
        books = []
        for isbn, book in self.books.items():
            status = 'available' if book.available else 'unavailable'
            books.append(f'{isbn}: {book.title} by {book.author} ({book.year}) - {status}')
        return '\n'.join(books)


