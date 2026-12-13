"""Расчёты по книгам. Результат печатается и записывается в results/answers.txt.

Функции только считают и возвращают результат; печатает и пишет в файл main().
"""
from load_data import BASE_DIR, load_books

# Две группы для сравнения (меняются здесь, в одном месте)
GENRE_A = "fantasy"
GENRE_B = "mystery"

# Жанр или год попадает в «рейтинг лидеров», только если в нём достаточно книг.
# Иначе одна случайная книга с высокой оценкой выиграла бы.
MIN_BOOKS_GENRE = 20
MIN_BOOKS_YEAR = 10


def mean(values):
    """Среднее арифметическое списка чисел."""
    return sum(values) / len(values)


def group_ratings(books, key):
    """Группирует рейтинги: {значение поля key: [рейтинги]}.

    Например, key="genre" -> {"fantasy": [4.4, 4.1, ...], ...}
    """
    groups = {}
    for book in books:
        groups.setdefault(book[key], []).append(book["rating"])
    return groups


def group_means(groups, min_books=1):
    """{группа: средний рейтинг}, только для групп с числом книг >= min_books."""
    return {name: mean(r) for name, r in groups.items() if len(r) >= min_books}


def best_group(means):
    """Название группы с наибольшим средним: ('fantasy', 4.1)."""
    name = max(means, key=means.get)
    return name, means[name]


def compare_groups(groups, name_a, name_b):
    """Сравнивает две группы: возвращает (среднее A, среднее B, число книг A, число книг B)."""
    a = groups[name_a]
    b = groups[name_b]
    return mean(a), mean(b), len(a), len(b)


def pages_per_rating(book):
    """Новый показатель, которого нет в CSV: страниц на единицу рейтинга."""
    return book["pages"] / book["rating"]


def main():
    books, total = load_books()

    avg_rating = mean([b["rating"] for b in books])

    by_genre = group_ratings(books, "genre")
    genre_means = group_means(by_genre, MIN_BOOKS_GENRE)
    top_genre, top_genre_mean = best_group(genre_means)

    by_year = group_ratings(books, "year")
    year_means = group_means(by_year, MIN_BOOKS_YEAR)
    top_year, top_year_mean = best_group(year_means)

    mean_a, mean_b, n_a, n_b = compare_groups(by_genre, GENRE_A, GENRE_B)

    avg_ppr = mean([pages_per_rating(b) for b in books])

    lines = [
        f"Строк прочитано из файла: {total}",
        f"Строк пригодных для анализа (есть жанр, рейтинг, страницы, год): {len(books)}",
        f"Средний рейтинг книг: {avg_rating:.2f}",
        f"Жанр с самым высоким средним рейтингом (жанры от {MIN_BOOKS_GENRE} книг): "
        f"{top_genre} ({top_genre_mean:.2f})",
        f"Год с самым высоким средним рейтингом (годы от {MIN_BOOKS_YEAR} книг): "
        f"{top_year} ({top_year_mean:.2f})",
        f"Средний рейтинг жанра «{GENRE_A}»: {mean_a:.2f} (книг: {n_a})",
        f"Средний рейтинг жанра «{GENRE_B}»: {mean_b:.2f} (книг: {n_b})",
        f"Среднее число страниц на единицу рейтинга: {avg_ppr:.1f}",
        "",
        "Средний рейтинг по жанрам:",
    ]
    for name in sorted(genre_means, key=genre_means.get, reverse=True):
        lines.append(f"  {name}: {genre_means[name]:.2f} (книг: {len(by_genre[name])})")
    lines.append("")
    lines.append("Средний рейтинг по годам публикации (с 1990 года):")
    for year in sorted(year_means):
        if year >= 1990:
            lines.append(f"  {year}: {year_means[year]:.2f} (книг: {len(by_year[year])})")

    text = "\n".join(lines) + "\n"
    print(text)

    out_path = BASE_DIR / "results" / "answers.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print("Записано в", out_path)


if __name__ == "__main__":
    main()
