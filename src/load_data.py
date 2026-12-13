"""Чтение data/source.csv.

Колонки файла: title, author, genre, rating, pages, year.
Функция load_books() возвращает список словарей — по одному на книгу.
"""
import csv
from pathlib import Path

# Путь считаем от расположения файла, поэтому запускать можно из любой папки.
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "source.csv"


def to_float(text):
    """'4.34' -> 4.34; пустую строку или мусор -> None."""
    try:
        return float(text)
    except ValueError:
        return None


def to_int(text):
    """'374' -> 374; пустую строку или мусор -> None."""
    try:
        return int(text)
    except ValueError:
        return None


def load_books(path=DATA_PATH):
    """Читает CSV.

    Возвращает два значения:
      books — список словарей только с полными строками
              (есть жанр, рейтинг, страницы и год);
      total — сколько всего строк данных прочитано из файла.
    """
    books = []
    total = 0
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            total += 1
            rating = to_float(row["rating"])
            pages = to_int(row["pages"])
            year = to_int(row["year"])
            genre = row["genre"].strip()
            if rating is None or pages is None or year is None or not genre:
                continue  # неполную строку пропускаем
            books.append({
                "title": row["title"],
                "author": row["author"],
                "genre": genre,
                "rating": rating,
                "pages": pages,
                "year": year,
            })
    return books, total


if __name__ == "__main__":
    books, total = load_books()
    print("Прочитано строк:", total)
    print("Пригодных для анализа:", len(books))
    print("Первая книга:", books[0])
