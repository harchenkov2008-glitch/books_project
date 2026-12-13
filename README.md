# Анализ книг: какие жанры и годы дают более высокий средний рейтинг

**Автор:** [впиши фамилию и имя]

**Исследовательский вопрос:** какие жанры и годы публикации дают более высокий средний рейтинг?

## Данные

- Источник: открытый датасет [goodbooks-10k-extended](https://github.com/malcolmosh/goodbooks-10k-extended) (файл `books_enriched.csv`, 10 000 книг). Лицензия — на странице репозитория.
- Дата скачивания: 13.12.2026.
- В репозитории лежит `data/source.csv` — тот же датасет, из которого оставлены 6 колонок: `title`, `author`, `genre`, `rating`, `pages`, `year`. В оригинале жанры записаны списком, взят первый жанр. Как получен файл — см. `src/prepare_data.py` (запускать не нужно).
- Строк в файле: 10 000. Для анализа пригодны 9 905 (у остальных нет страниц, года или жанра).

## Как запустить

Нужен Python 3 и библиотеки из `requirements.txt`. Команды выполняются из корня проекта.

```
python -m pip install -r requirements.txt
python src/analysis.py      # расчёты, пишет results/answers.txt
python src/numpy_block.py   # блок NumPy
python src/charts.py        # четыре графика в charts/
```

## Что где лежит

- `src/load_data.py` — чтение CSV; `src/analysis.py` — расчёты; `src/numpy_block.py` — NumPy; `src/charts.py` — графики.
- `results/answers.txt` — результаты расчётов.
- `charts/` — 4 графика.
- `report.md` — пять выводов и ограничение данных.

## Дашборд

Дашборд в Yandex DataLens: ссылка в `dashboard/LINK.txt`, скриншот — `dashboard/dashboard.png`.
