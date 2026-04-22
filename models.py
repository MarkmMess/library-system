
class Book:
    def __init__(self, isbn, title, author, year, available=True):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.year = year
        self.available = available

    def __repr__(self):
        return f'{self.title} {self.author} {self.year} {self.available}'

    def __copy__(self):
        return Book(self.isbn, self.title, self.author, self.year, self.available)
