from library import Library
from models import Book, Finder

import pytest

library = Library()

class Test:

    data = {'isbn': '1234', 'title': 'Test Title', 'author': '<NAME>', 'year': '2008'}

    def test_create(self):
        assert library.__setitem__(self.data['isbn'], Book(**self.data)) is None

    def test_create_with_error(self):
        with pytest.raises(ValueError):
            library.__setitem__(self.data['isbn'], Book(**self.data))

    def test_get(self):
        assert library.__getitem__(self.data['isbn'])

    def test_get_with_error(self):
        with pytest.raises(ValueError):
            library.__getitem__('123')

    def test_borrow_book(self):
        result = library.borrow_book(self.data['isbn'])
        assert result.available == False

    def test_borrow_book_error(self):
        with pytest.raises(ValueError):
            library.borrow_book(self.data['isbn'])

    def test_return_book(self):
        result = library.return_book(self.data['isbn'])
        assert result.available == True

    def test_return_book_error(self):
        with pytest.raises(ValueError):
            library.return_book(2)

    def test_find_from_year(self):
        result = library.find_from(Finder(year=True, data=self.data['year']))
        assert result == ['1234']

    def test_find_from_author(self):
        result = library.find_from(Finder(author=True, data=self.data['author']))
        assert result == ['1234']

    def test_find_from_years(self):
        library.__setitem__('222', Book('222', '222', '222', '2008'))
        result = library.find_from(Finder(year=True, data=self.data['year']))
        assert result == ['1234', '222']

    def test_find_from_year_error(self):
        with pytest.raises(ValueError):
            library.find_from(Finder(year=True, data='9999'))

    def test_find_from_author_error(self):
        with pytest.raises(ValueError):
            library.find_from(Finder(author=True, data='9999'))


    def test_delete(self):
        assert library.__delitem__(self.data['isbn']) is None
        assert library.__delitem__('222') is None

    def test_delete_with_error(self):
        with pytest.raises(ValueError):
            library.__delitem__(self.data['isbn'])
