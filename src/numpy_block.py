"""Небольшой блок NumPy. Все массивы строятся из data/source.csv."""
import numpy as np

from load_data import load_books


def main():
    books, _ = load_books()

    # --- одномерный массив: рейтинги всех книг ---
    values = np.array([b["rating"] for b in books])
    print("shape рейтингов:", values.shape)
    print("среднее и максимум:", values.mean(), values.max())

    above_average = values[values > values.mean()]
    print("книг с рейтингом выше среднего:", len(above_average))

    # --- таблица из двух столбцов: страницы и рейтинг ---
    table = np.array([[b["pages"], b["rating"]] for b in books])
    print("shape таблицы:", table.shape)
    print("первые 3 строки, 2 столбца:")
    print(table[:3, :2])

    # связь страниц и рейтинга (пригодится для вывода в report.md)
    corr = np.corrcoef(table[:, 0], table[:, 1])[0, 1]
    print("корреляция страниц и рейтинга:", round(corr, 3))


if __name__ == "__main__":
    main()
