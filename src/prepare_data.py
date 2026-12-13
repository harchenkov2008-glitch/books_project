"""Подготовка data/source.csv из открытого датасета goodbooks-10k-extended.

Запускать НЕ нужно: готовый data/source.csv уже лежит в репозитории.
Скрипт нужен, чтобы было видно, как получен файл из оригинала.

Оригинал (10 000 книг):
https://github.com/malcolmosh/goodbooks-10k-extended  (файл books_enriched.csv)

Что делает скрипт:
- оставляет 6 нужных колонок;
- в оригинале жанры лежат списком, берём ПЕРВЫЙ жанр списка;
- год и страницы приводит к целым числам (пропуски остаются пустыми).
"""
import ast
import csv
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
OUT = BASE_DIR / "data" / "source.csv"


def to_int(text):
    """'2008.0' -> '2008'; пусто или 0 -> '' (значение неизвестно)."""
    text = text.strip()
    if not text:
        return ""
    value = int(float(text))
    return str(value) if value != 0 else ""


def first_item(text):
    """"['fiction', 'fantasy']" -> 'fiction'."""
    try:
        items = ast.literal_eval(text)
    except (ValueError, SyntaxError):
        return ""
    return items[0] if items else ""


def main(original_path):
    with open(original_path, encoding="utf-8", newline="") as src, \
         open(OUT, "w", encoding="utf-8", newline="") as dst:
        reader = csv.DictReader(src)
        writer = csv.writer(dst)
        writer.writerow(["title", "author", "genre", "rating", "pages", "year"])
        for row in reader:
            writer.writerow([
                row["title"],
                first_item(row["authors"]),
                first_item(row["genres"]),
                row["average_rating"],
                to_int(row["pages"]),
                to_int(row["original_publication_year"]),
            ])
    print("Готово:", OUT)


if __name__ == "__main__":
    # python src/prepare_data.py путь/к/books_enriched.csv
    main(sys.argv[1])
