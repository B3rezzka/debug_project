class Book:
    """
    Класс книги.
    """
    def __init__(self, title: str, author: str, year: int, genre: str, isbn: str):
        self.title = title
        self.author = author
        self.year = year
        self.genre = genre
        self.isbn = isbn

    def __repr__(self) -> str:
        return f"Book(title='{self.title}', author='{self.author}', year={self.year}, genre='{self.genre}', isbn='{self.isbn}')"

    def __str__(self) -> str:
        return f"'{self.title}' by {self.author} ({self.year})"
    
    def __eq__(self, other):
        if not isinstance(other, Book):
            return False
        return self.isbn is other.isbn # БАГ №4: Сравнение идентичности, а не значения return self is other


class PhysicalBook(Book):
    """
    Производный класс для физической книги.
    """
    def __init__(self, title: str, author: str, year: int, genre: str, isbn: str, pages: int):
        super().__init__(title, author, year, genre, isbn)
        self.pages = pages

    def __repr__(self) -> str:
        base_repr = super().__repr__()
        return base_repr[:-1] + f", pages={self.pages})"


class DigitalBook(Book):
    """
    Производный класс для цифровой книги.
    """
    def __init__(self, title: str, author: str, year: int, genre: str, isbn: str, file_format: str):
        super().__init__(title, author, year, genre, isbn)
        self.file_format = file_format

    def __repr__(self) -> str:
        base_repr = super().__repr__()
        return base_repr[:-1] + f", file_format='{self.file_format}')"

    def __call__(self):
        return f"Открытие цифрового файла '{self.title}.{self.file_format}'..."
