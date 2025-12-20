from typing import List
from src_buggy.collection import BookCollection, IndexDict
from src_buggy.models import Book

class Library:
    """
    Класс, представляющий библиотеку.
    """
    def __init__(self):
        self.books = BookCollection()
        self.indices = IndexDict()

    def add_book(self, book: Book):
        """
        Добавляет книгу в библиотеку.
        """
        self.books.append(book)
        self.indices.add_book(book)

    def remove_book_by_isbn(self, isbn: str):
        """
        Удаляет книгу по ISBN из библиотеки.
        """
        books_to_remove = self.indices.get('isbn', isbn)
        if books_to_remove:
            book = books_to_remove[0]
            self.books.remove(book)
            self.indices.remove_book(book)

    def get_book_by_isbn(self, isbn: str) -> Book | None:
        """
        Получает книгу по ISBN.
        """
        books = self.indices.get('isbn', isbn)
        return books[0] if books else None

    def find_books_by_author(self, author: str) -> List[Book]:
        """
        Ищет книги по автору, используя индекс.
        """
        return self.indices.get('author', author)

    def find_books_by_genre(self, genre: str) -> List[Book]:
        """Ищет книги по жанру, перебирая коллекцию."""
        results = []
        # --- БАГ №5: Изменение коллекции во время итерации
        for book in self.books:
            if book.genre == genre:
                results.append(book)
            if book.genre == "Ужасы": # Условие для бага
                self.books.remove(book) # БАГ №5: Изменение коллекции во время итерации!
        return results

    def find_books_by_year(self, year: int) -> List[Book]:
        """
        Ищет книги по году, используя индекс.
        """
        return self.indices.get('year', year)