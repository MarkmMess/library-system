# Library Management System

Console application for managing library book catalog. Built with Python and SQLite.

## Features

- Add new books with ISBN, title, author, year
- Search books by ISBN
- Delete books from catalog
- Borrow and return books with availability tracking
- List all books in library
- Search books by author or publication year
- Persistent data storage using SQLite database

## Project Structure
```
library_system/
├── main.py # Application entry point and CLI
├── library.py # Library class with core logic
├── models.py # Book data model
├── database.py # Database operations
├── utils.py # Error handling decorator
├── tests.py # Unit tests
└── books.db # SQLite database file
```

## Requirements

- Python 3.8 or higher
- pytest (for running tests)

No external dependencies required. Uses Python standard library only.

## Installation

Clone the repository:

```bash
git clone https://github.com/MarkmMess/library-system.git
cd library-system
```

## Usage

Run the application:

```bash
python main.py
```

### Menu options:

```
1. Add a book
2. Find a book by ISBN
3. Delete a book by ISBN
4. Borrow a book
5. Return a book
6. Show all books
7. Find a book by author/year
0. Exit
```

## Example
Add a book:
```
Enter number: 1
ISBN: 978-5-699-12345-6
Title: War and Peace
Author: Leo Tolstoy
Year: 1869
Book added successfully
```

Borrow a book:

```
text
Enter number: 4
ISBN: 978-5-699-12345-6
You borrowed: War and Peace
```
## Testing
Run tests with pytest:
```bash
pytest tests.py
```

Test coverage includes:
- Book creation and duplicates
- ISBN lookup
- Borrow and return operations
- Search functionality
- Error cases

Errors display user-friendly messages without crashing.
## Class Reference
### Library

| Method | Parameters | Return | Description |
|--------|------------|-------|-------------|
| `__setitem__` | `isbn: str, book: Book` | `None` | Add book to library |
| `__getitem__` | `isbn: str` | `Book` | Get book by ISBN |
| `__delitem__` | `isbn: str` |`None`  | Remove book, returns confirmation |
| `borrow_book` | `isbn: str` | `Book` | Borrow available book |
| `return_book` | `isbn: str` | `Book` | Return borrowed book |
| `find_from` | `author: str, year: str, data: str` | `list` | Search by author or year |
| `list_available_books` | `None` | `list` | Get all book ISBNs |


### Book

| Attribute | Type | Description |
|-----------|------|-------------|
| `isbn` | `str` | Book identifier |
| `title` | `str` | Book title |
| `author` | `str` | Author name |
| `year` | `str` | Publication year |
| `available` | `bool` | Availability status |

## Possible Improvements
- User authentication for librarian/patron roles

- Due dates and fine calculation

- CSV import/export

- Web interface

- Book cover images support

## Author
MarkmMess