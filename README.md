# Скрипты конвертации Markdown → PDF/DOCX

## 📋 Описание

Два скрипта для объединения нескольких MD файлов в один документ:
- `md_to_pdf.py` - генерация PDF
- `md_to_docx.py` - генерация DOCX

## 🚀 Установка зависимостей

\`\`\`bash
pip install reportlab markdown beautifulsoup4 python-docx
\`\`\`

## 🎯 Настройка шрифтов для PDF

### Вариант 1: Встроенные шрифты (рекомендуется)
Скрипт автоматически использует встроенный **Helvetica** с полной поддержкой кириллицы. Никаких дополнительных файлов не требуется!

\`\`\`json
{
  "fonts": {}
}
\`\`\`

### Вариант 2: Пользовательские TTF шрифты
Для использования своих шрифтов (например, DejaVu Sans):

1. Скачайте шрифты: https://dejavu-fonts.github.io/
2. Распакуйте TTF файлы в папку `fonts/`
3. **Важно**: нужны все 4 файла для корректной работы bold/italic!

\`\`\`json
{
  "fonts": {
    "regular": "fonts/DejaVuSans.ttf",
    "bold": "fonts/DejaVuSans-Bold.ttf",
    "italic": "fonts/DejaVuSans-Oblique.ttf",
    "bold_italic": "fonts/DejaVuSans-BoldOblique.ttf"
  }
}
\`\`\`

## ⚙️ Конфигурация

Отредактируйте `config.json`:

\`\`\`json
{
  "title": "Название документа",
  "base_path": "docs",
  "font_size": 11,
  "fonts": {
    "regular": "fonts/DejaVuSans.ttf",
    "bold": "fonts/DejaVuSans-Bold.ttf",
    "italic": "fonts/DejaVuSans-Oblique.ttf",
    "bold_italic": "fonts/DejaVuSans-BoldOblique.ttf"
  },
  "files": [
    {
      "path": "01-introduction.md",
      "page_break": true
    },
    {
      "path": "02-api.md",
      "page_break": true
    }
  ]
}
\`\`\`

### Параметры:

- `title` - заголовок на первой странице
- `base_path` - базовая папка с MD файлами (относительно скрипта)
- `font_size` - размер основного шрифта
- `fonts` - пути к TTF файлам для PDF (опционально)
- `files` - массив файлов в порядке объединения
  - `path` - путь к MD файлу
  - `page_break` - разрыв страницы после файла (true/false)

## 📦 Запуск

### Генерация PDF:

\`\`\`bash
cd scripts
python md_to_pdf.py
\`\`\`

Результат: `output.pdf`

### Генерация DOCX:

\`\`\`bash
cd scripts
python md_to_docx.py
\`\`\`

Результат: `output.docx`

### Указать свой config и output:

\`\`\`python
# В скрипте или через параметры
generate_pdf(config_path='my_config.json', output_file='my_document.pdf')
generate_docx(config_path='my_config.json', output_file='my_document.docx')
\`\`\`

## 🎨 Поддержка Markdown

Оба скрипта поддерживают:
- ✅ Заголовки (H1-H6)
- ✅ Параграфы с форматированием (**bold**, *italic*)
- ✅ Списки (маркированные и нумерованные)
- ✅ Код (inline и блоки)
- ✅ Таблицы (базовая поддержка)
- ✅ Полная кириллица

## 🔧 Устранение проблем

### ❌ Черные квадраты вместо русских букв (Windows)

**Причина:** Шрифты DejaVu не установлены в системе.

**Решение:**
1. Скачайте DejaVu шрифты: https://dejavu-fonts.github.io/Download.html
2. Распакуйте архив и зайдите в папку `ttf`
3. Установите 4 файла (правой кнопкой → Установить):
   - `DejaVuSans.ttf`
   - `DejaVuSans-Bold.ttf`
   - `DejaVuSans-Oblique.ttf`
   - `DejaVuSans-BoldOblique.ttf`
4. Перезапустите скрипт

**Альтернатива:** Создайте папку `fonts` рядом со скриптом и скопируйте туда эти 4 файла.

### ❌ Permission denied / Файл заблокирован

**Причина:** PDF файл открыт в программе просмотра (Adobe Reader, Chrome, Edge и т.д.)

**Решение:**
1. **ЗАКРОЙТЕ PDF ФАЙЛ** в программе просмотра
2. Запустите скрипт снова

**Автоматическое решение:** Скрипт создаст новый файл с timestamp если старый заблокирован:
- `output.pdf` → `output_20240115_143052.pdf`

### ❌ Ошибка: "Can't map determine family/bold/italic for dejavusans"

**Причина:** ReportLab не может найти bold/italic варианты шрифта.

**Решение:**
1. Убедитесь, что все 4 файла шрифта существуют и пути правильные
2. ИЛИ удалите секцию `fonts` или оставьте пустой объект `{}` - скрипт переключится на Times-Roman

### ❌ Файл создается пустой

**Причина:** Неправильный путь к MD файлам.

**Решение:** Проверьте `config.json`:
- `base_path` должен указывать на папку с вашими MD файлами (или `"."` для текущей папки)
- `files[].path` должен быть правильным путем от `base_path`

**Пример для файла в той же папке что и скрипт:**
\`\`\`json
{
  "base_path": ".",
  "files": [
    {
      "path": "Adspirin_techdoc_final.md",
      "page_break": false
    }
  ]
}
\`\`\`

## 💡 Советы

1. **Для старых машин**: встроенный Helvetica работает идеально без дополнительных файлов
2. **README не включается**: добавляйте в `files` только нужные документы
3. **Порядок важен**: файлы объединяются строго по списку в config
4. **Добавление файлов**: просто добавьте новый объект в массив `files`
5. **Все 4 шрифта**: если используете TTF, нужны regular, bold, italic и bold_italic

## 🔧 Структура проекта

\`\`\`
your-repo/
├── docs/
│   ├── 01-introduction.md
│   ├── 02-architecture.md
│   └── 03-api.md
├── scripts/
│   ├── md_to_pdf.py
│   ├── md_to_docx.py
│   ├── config.json
│   └── README.md
├── fonts/ (опционально)
│   ├── DejaVuSans.ttf
│   ├── DejaVuSans-Bold.ttf
│   ├── DejaVuSans-Oblique.ttf
│   └── DejaVuSans-BoldOblique.ttf
└── README.md (основной, не включается)
