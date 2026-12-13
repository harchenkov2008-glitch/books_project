"""Четыре графика в папку charts/."""
import matplotlib
matplotlib.use("Agg")  # рисуем только в файлы, без окна
import matplotlib.pyplot as plt

from analysis import group_means, group_ratings, MIN_BOOKS_YEAR
from load_data import BASE_DIR, load_books

CHARTS_DIR = BASE_DIR / "charts"
FIRST_YEAR = 1950  # до этого года книг по каждому году слишком мало


def save(fig, name):
    fig.savefig(CHARTS_DIR / name, dpi=160, bbox_inches="tight")
    plt.close(fig)
    print("Сохранено: charts/" + name)


def chart_line_years(books):
    """Линия: средний рейтинг по годам публикации."""
    year_means = group_means(group_ratings(books, "year"), MIN_BOOKS_YEAR)
    years = [y for y in sorted(year_means) if y >= FIRST_YEAR]
    means = [year_means[y] for y in years]

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(years, means, marker="o")
    ax.set_title("Средний рейтинг по годам публикации")
    ax.set_xlabel("Год публикации")
    ax.set_ylabel("Средний рейтинг")
    ax.grid(alpha=0.3)
    save(fig, "rating_by_year.png")


def chart_bar_genres(books):
    """Столбцы: средний рейтинг по жанрам (10 самых больших жанров)."""
    by_genre = group_ratings(books, "genre")
    biggest = sorted(by_genre, key=lambda g: len(by_genre[g]), reverse=True)[:10]
    means = group_means(by_genre)
    genres = sorted(biggest, key=lambda g: means[g], reverse=True)
    values = [means[g] for g in genres]

    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.bar(genres, values)
    ax.bar_label(bars, fmt="%.2f")
    ax.set_ylim(0, 5)  # ось с числами начинается с нуля
    ax.set_title("Средний рейтинг по жанрам (10 самых больших жанров)")
    ax.set_xlabel("Жанр")
    ax.set_ylabel("Средний рейтинг")
    plt.setp(ax.get_xticklabels(), rotation=30, ha="right")
    save(fig, "rating_by_genre.png")


def chart_hist_ratings(books):
    """Гистограмма: распределение рейтингов."""
    ratings = [b["rating"] for b in books]

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(ratings, bins=20)
    ax.set_title("Распределение рейтингов книг")
    ax.set_xlabel("Рейтинг")
    ax.set_ylabel("Число книг")
    save(fig, "rating_hist.png")


def chart_scatter_pages(books):
    """Точки: число страниц и рейтинг."""
    pages = [b["pages"] for b in books]
    ratings = [b["rating"] for b in books]

    fig, ax = plt.subplots(figsize=(9, 6))
    ax.scatter(pages, ratings, s=10, alpha=0.3)
    ax.set_xlim(0, 1500)  # единичные очень толстые книги не растягивают график
    ax.set_title("Число страниц и рейтинг")
    ax.set_xlabel("Число страниц")
    ax.set_ylabel("Рейтинг")
    save(fig, "pages_vs_rating.png")


def main():
    CHARTS_DIR.mkdir(exist_ok=True)
    books, _ = load_books()
    chart_line_years(books)
    chart_bar_genres(books)
    chart_hist_ratings(books)
    chart_scatter_pages(books)


if __name__ == "__main__":
    main()
