from src.models import Book
from src.library import Library

def test_library_basics():
    lib = Library()
    b1 = Book("A", "Author1", 2000, "G1", "1")
    b2 = Book("B", "Author2", 2001, "G2", "2")
    lib.add_book(b1)
    lib.add_book(b2)
    assert len(lib.books) == 2
    assert lib.get_book_by_isbn("1") == b1
    assert lib.get_book_by_isbn("nonexistent") is None
    author_books = lib.find_books_by_author("Author1")
    assert len(author_books) == 1
    assert author_books[0] == b1
    genre_books = lib.find_books_by_genre("G2")
    assert len(genre_books) == 1
    assert genre_books[0] == b2
    lib.remove_book_by_isbn("1")
    assert len(lib.books) == 1
    assert lib.get_book_by_isbn("1") is None
    assert len(lib.find_books_by_author("Author1")) == 0