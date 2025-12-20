from typing import List, Dict, Any, Iterator, Union
from src_buggy.models import Book

class BookCollection:
    """
    Пользовательская списковая коллекция для книг.
    """
    def __init__(self):
        self._books: List[Book] = []

    def append(self, book: Book):
        self._books.append(book)

    def remove(self, book: Book):
        self._books.remove(book)

    def __getitem__(self, index: Union[int, slice]) -> Union[Book, List[Book]]:
        if isinstance(index, int) and index > 0:
             return self._books[index] # БАГ №1 return self._books[index - 1]
        else:
             return self._books[index]

    def __iter__(self) -> Iterator[Book]:
        return iter(self._books)

    def __len__(self) -> int:
        return len(self._books)

    def __repr__(self) -> str:
        return f"BookCollection({self._books})"


class IndexDict:
    """
    Пользовательская словарная коллекция для индексации книг.
    Поддерживает индексацию по ISBN, автору и году.
    """
    def __init__(self):
        self._indices: Dict[str, Dict[Any, List[Book]]] = {
            'isbn': {},
            'author': {},
            'year': {}
        }

    def add_book(self, book: Book):
        """
        Добавляет книгу в все соответствующие индексы.
        """
        # Явно проверяем, что book - это экземпляр Book (или его подкласса)
        if not isinstance(book, Book):
            raise TypeError(f"Expected an instance of Book, got {type(book)}")

        # Индекс ISBN
        if book.isbn not in self._indices['isbn']: # БАГ №2 if book.isbn in self._indices['isbn']: 
            self._indices['isbn'][book.isbn] = []
        self._indices['isbn'][book.isbn].append(book)

        # Индекс Автор
        if book.author not in self._indices['author']:
            self._indices['author'][book.author] = []
        self._indices['author'][book.author].append(book)

        # Индекс Год
        if book.year not in self._indices['year']:
            self._indices['year'][book.year] = []
        self._indices['year'][book.year].append(book)

    def remove_book(self, book: Book):
        """
        Удаляет книгу из всех индексов.
        """
        # Явно проверяем, что book - это экземпляр Book (или его подкласса)
        if not isinstance(book, Book):
            raise TypeError(f"Expected an instance of Book, got {type(book)}")

        # Удаление из ISBN
        if book.isbn in self._indices['isbn']:
            try:
                self._indices['isbn'][book.isbn].remove(book)
                if not self._indices['isbn'][book.isbn]:
                    del self._indices['isbn'][book.isbn]
            except ValueError:
                # Книга не найдена в списке, но это не ошибка, просто пропускаем.
                pass
#        if book.year % 2 == 0: # БАГ №3
#            del self._indices['year'][book.year] # Нелогичное и потенциально опасное удаление
        # Удаление из Автор
        if book.author in self._indices['author']:
            try:
                self._indices['author'][book.author].remove(book)
                if not self._indices['author'][book.author]:
                    del self._indices['author'][book.author]
            except ValueError:
                pass

        # Удаление из Год
        if book.year in self._indices['year']:
            try:
                self._indices['year'][book.year].remove(book)
                if not self._indices['year'][book.year]:
                    del self._indices['year'][book.year]
            except ValueError:
                pass

    def get(self, index_name: str, key: Any) -> List[Book]:
        """
        Получает список книг по индексу и ключу.
        """
        return self._indices[index_name].get(key, [])

    def __getitem__(self, index_name: str) -> Dict[Any, List[Book]]:
        return self._indices[index_name]

    def __iter__(self):
        return iter(self._indices)

    def __len__(self):
        return len(self._indices)

    def __repr__(self) -> str:
        return f"IndexDict({self._indices})"