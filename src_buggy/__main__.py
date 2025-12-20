import random
from src_buggy.library import Library
from src_buggy.models import Book

def generate_random_book():
    """Генерирует случайную книгу для симуляции."""
    titles = ["Название 1", "Заголовок 2", "Книга 3", "Роман 4", "Поэма 5"]
    authors = ["Автор A", "Писатель B", "Мастер C", "Классик D", "Современник E"]
    genres = ["Фантастика", "Драма", "Ужасы", "Роман", "Поэзия", "Фэнтези"]
    
    return Book(
        title=random.choice(titles),
        author=random.choice(authors),
        year=random.randint(1800, 2025),
        genre=random.choice(genres),
        isbn=f"{random.randint(9780000000000, 9789999999999)}"
    )

def run_simulation(steps: int = 20, seed: int | None = None) -> None:
    """
    Функция симуляции для библиотеки.
    Выполняет 'steps' шагов, используя 'seed' для инициализации random.
    """
    if seed is not None:
        random.seed(seed)
    library = Library()
    for i in range(steps):
        event_type = random.choice([
            "add_book", "remove_random_book", "search_author", 
            "search_genre", "search_year", "get_by_isbn", "get_nonexistent"
        ])
        print(f"Шаг {i+1}: {event_type}")
        try:
            if event_type == "add_book":
                book = generate_random_book()
                library.add_book(book)
                print(f"  Добавлена книга: '{book.title}' ({book.author})")
            elif event_type == "remove_random_book":
                if len(library.books) > 0:
                    random_index = random.randint(0, len(library.books) - 1)
                    book_to_remove = library.books[random_index]
                    library.remove_book_by_isbn(book_to_remove.isbn)
                    print(f"  Удалена книга: '{book_to_remove.title}' ({book_to_remove.author})")
                else:
                    print("  Библиотека пуста, невозможно удалить.")
            elif event_type == "search_author":
                if library.indices['author']:
                     author = random.choice(list(library.indices['author'].keys()))
                     results = library.find_books_by_author(author)
                     print(f"  Найдено {len(results)} книг(и) по автору '{author}': {[b.title for b in results]}")
                else:
                     print("  Индекс авторов пуст.")
            elif event_type == "search_genre":
                genre = random.choice(["Фантастика", "Драма", "Ужасы", "Роман", "Поэзия", "Фэнтези"])
                results = library.find_books_by_genre(genre)
                print(f"  Найдено {len(results)} книг(и) по жанру '{genre}': {[b.title for b in results]}")
            elif event_type == "search_year":
                year = random.randint(1800, 2025)
                results = library.find_books_by_year(year)
                print(f"  Найдено {len(results)} книг(и) за {year} год: {[b.title for b in results]}")
            elif event_type == "get_by_isbn":
                 if library.indices['isbn']:
                     isbn = random.choice(list(library.indices['isbn'].keys()))
                     book = library.get_book_by_isbn(isbn)
                     if book:
                         print(f"Получена книга по ISBN '{isbn}': '{book.title}' ({book.author})")
                     else:
                         print(f"Ошибка: книга с ISBN '{isbn}' не найдена.")
                 else:
                     print("  Индекс ISBN пуст.")
            elif event_type == "get_nonexistent":
                fake_isbn = "0000000000000"
                book = library.get_book_by_isbn(fake_isbn)
                if book is None:
                    print(f"Попытка получить несуществующую книгу с ISBN '{fake_isbn}'. Результат: None (ожидаемое поведение).")
                else:
                    print(f"Ошибка: получена книга с несуществующим ISBN '{fake_isbn}'!")
        except Exception as e:
            raise ValueError(f"Произошла ошибка во время события '{event_type}': {e}")

if __name__ == "__main__":
    run_simulation(steps=20, seed=random.randint(1, 100))
