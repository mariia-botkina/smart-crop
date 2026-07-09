# EasyCrop — Smart Ball Crop Studio

Интерактивный инструмент на Python + OpenCV для быстрой обрезки фотографий
в квадрат с центрированием круглого объекта (например, мяча). Наводишь круг
на объект — скрипт вырезает квадрат так, чтобы объект занимал заданную долю
кадра, и сохраняет результат сразу в трёх размерах.

*An interactive Python + OpenCV tool for quickly cropping photos into squares
centered on a round object (e.g. a ball). Draw a circle over the object and the
script exports a square crop where the object fills a set share of the frame, in
three sizes at once.*

---

## Возможности / Features

- Рисование круга мышью прямо на фото (перетаскивание).
- Точная подстройка стрелками / клавишами `W`/`S` (позиция и размер).
- Объект занимает заданную долю кадра (по умолчанию 80%).
- Автозаполнение краёв отражением (`BORDER_REFLECT_101`), если кроп выходит
  за границы снимка.
- Экспорт в квадрат сразу в трёх размерах: 2000, 1200, 800 px.

## Установка / Installation

```bash
git clone https://github.com/<your-username>/easycrop.git
cd easycrop

python -m venv .venv
# Windows:  .venv\Scripts\activate
# macOS/Linux:  source .venv/bin/activate

pip install -r requirements.txt
```

## Использование / Usage

1. Положи фото (`.jpg`, `.jpeg`, `.png`, `.webp`) в папку со скриптом.
2. Запусти:

   ```bash
   python smart_crop.py
   ```

3. Откроется окно **CROP STUDIO**. Управление:

   | Действие / Action            | Клавиши / Keys                     |
   | ---------------------------- | ---------------------------------- |
   | Нарисовать круг / Draw circle | Левая кнопка мыши + тянуть          |
   | Двигать круг / Move          | Стрелки или `I` `J` `K` `L`        |
   | Менять размер / Resize       | `W` / `S` (или `+` / `-`)          |
   | Сохранить / Save             | `Пробел` / `Space`                 |
   | Выход / Quit                 | `Esc`                              |

4. Готовые кропы появятся в папке `done_final/` с именами вида
   `IMG_1234_2000.jpg`, `IMG_1234_1200.jpg`, `IMG_1234_800.jpg`.

## Настройки / Configuration

В начале `smart_crop.py`:

```python
SIZES = [2000, 1200, 800]   # размеры экспорта / export sizes (px)
BALL_PERCENT = 0.80         # доля кадра под объект / object fills 80% of frame
OUTPUT_DIR = 'done_final'   # папка результата / output folder
```

## Замечания / Notes

- Обрезанные фотографии и папки результатов (`done_*/`), а также исходные
  снимки в Git **не попадают** — см. `.gitignore`. Репозиторий содержит только
  код.
- *Cropped photos and result folders (`done_*/`), as well as source images, are
  **excluded** from Git — see `.gitignore`. The repo ships code only.*

## Лицензия / License

MIT — см. файл [LICENSE](LICENSE).
