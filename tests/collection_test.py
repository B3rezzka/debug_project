import pytest
from src.models import Book
from src.collection import BookCollection, IndexDict

def test_bookcollection_basics():
    bc = BookCollection()
    b1 = Book("A", "AA", 2000, "G1", "1")
    b2 = Book("B", "BB", 2001, "G2", "2")
    assert len(bc) == 0
    bc.append(b1)
    assert len(bc) == 1
    assert bc[0] == b1
    bc.append(b2)
    assert len(bc) == 2
    assert bc[-1] == b2 # Индексация с конца
    assert bc[0:1][0] == b1 # Срез
    bc.remove(b1)
    assert len(bc) == 1
    assert bc[0] == b2

def test_indexdict_basics():
    idx = IndexDict()
    b1 = Book("A", "Author1", 2000, "G1", "1")
    b2 = Book("B", "Author1", 2001, "G2", "2")

    idx.add_book(b1)
    idx.add_book(b2)

    # Проверка индексов
    assert len(idx.get('author', 'Author1')) == 2
    assert len(idx.get('isbn', '1')) == 1
    assert len(idx.get('year', 2001)) == 1

    # Проверка удаления
    idx.remove_book(b1)
    assert len(idx.get('author', 'Author1')) == 1
    assert len(idx.get('isbn', '1')) == 0 # Индекс isbn должен стать пустым

def test_indexdict_errors():
    """Тестирует реакцию IndexDict на некорректные данные."""
    idx = IndexDict()
    with pytest.raises(TypeError):
        idx.add_book("not_a_book")

    with pytest.raises(TypeError):
        idx.remove_book("not_a_book")

    # Проверка получения несуществующего ключа
    assert idx.get('isbn', 'fake') == []