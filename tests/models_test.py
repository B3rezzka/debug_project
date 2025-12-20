from src.models import Book, PhysicalBook, DigitalBook

def test_book_basic():
    b = Book("Title", "Author", 2000, "Genre", "123")
    assert b.title == "Title"
    assert b.author == "Author"
    assert b.year == 2000
    assert b.genre == "Genre"
    assert b.isbn == "123"
    assert isinstance(str(b), str)
    assert isinstance(repr(b), str)

def test_inheritance():
    pb = PhysicalBook("PTitle", "PAuthor", 2001, "PGenre", "P123", 100)
    db = DigitalBook("DTitle", "DAuthor", 2002, "DGenre", "D123", "pdf")

    assert isinstance(pb, Book)
    assert isinstance(db, Book)
    assert pb.pages == 100
    assert db.file_format == "pdf"

def test_digital_book_call():
    db = DigitalBook("DTitle", "DAuthor", 2002, "DGenre", "D123", "mobi")
    result = db()
    assert "mobi" in result
    assert db.title in result