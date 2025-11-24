"""
Скрипт для объединения MD файлов в один DOCX
Поддержка кириллицы, настройка шрифтов
"""

import os
import json
from pathlib import Path
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
import markdown
from bs4 import BeautifulSoup


def load_config(config_path='config.json'):
    """Загрузка конфигурации из JSON файла"""
    with open(config_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def read_md_file(file_path):
    """Чтение MD файла"""
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()


def set_font(run, font_config):
    """Установка шрифта для текста"""
    font_name = font_config.get('family', 'Arial')
    font_size = font_config.get('size', 11)

    run.font.name = font_name
    run.font.size = Pt(font_size)


def add_heading(doc, text, level, font_config):
    """Добавление заголовка"""
    heading = doc.add_heading(text, level=level)
    for run in heading.runs:
        run.font.name = font_config.get('family', 'Arial')
        size = font_config.get('size', 11) + (16 - level * 2)
        run.font.size = Pt(size)
        run.font.color.rgb = RGBColor(51, 51, 51)


def add_paragraph(doc, text, font_config, is_code=False):
    """Добавление параграфа"""
    para = doc.add_paragraph()
    run = para.add_run(text)

    if is_code:
        run.font.name = 'Arial'
        run.font.size = Pt(font_config.get('size', 12) - 1)
        para.paragraph_format.left_indent = Inches(0.5)
        para.paragraph_format.right_indent = Inches(0.5)
        # Светло-серый фон для кода (эмуляция)
    else:
        set_font(run, font_config)
        para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY


def md_to_docx_elements(doc, md_text, font_config):
    """Конвертация Markdown в элементы DOCX"""
    # Конвертируем MD в HTML
    html = markdown.markdown(md_text, extensions=['extra', 'codehilite', 'tables'])
    soup = BeautifulSoup(html, 'html.parser')

    for element in soup.find_all(recursive=False):
        if element.name in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
            level = int(element.name[1])
            text = element.get_text()
            add_heading(doc, text, level, font_config)

        elif element.name == 'p':
            text = element.get_text()
            if text.strip():
                add_paragraph(doc, text, font_config)

        elif element.name == 'pre':
            code_text = element.get_text()
            for line in code_text.split('\n'):
                if line.strip():
                    add_paragraph(doc, line, font_config, is_code=True)

        elif element.name == 'ul':
            for li in element.find_all('li', recursive=False):
                text = li.get_text()
                para = doc.add_paragraph(text, style='List Bullet')
                for run in para.runs:
                    set_font(run, font_config)

        elif element.name == 'ol':
            for li in element.find_all('li', recursive=False):
                text = li.get_text()
                para = doc.add_paragraph(text, style='List Number')
                for run in para.runs:
                    set_font(run, font_config)

        elif element.name == 'hr':
            doc.add_paragraph('_' * 50)


def generate_docx(config_path='config.json', output_file='output.docx'):
    """Главная функция генерации DOCX"""
    print("🚀 Начало генерации DOCX...")

    # Загружаем конфигурацию
    config = load_config(config_path)

    # Создаем документ
    doc = Document()

    # Настройки шрифта
    font_config = {
        'family': config.get('font_family', 'Arial'),
        'size': config.get('font_size', 11)
    }

    # Добавляем заголовок документа
    if 'title' in config:
        title = doc.add_heading(config['title'], 0)
        for run in title.runs:
            run.font.name = font_config['family']
            run.font.size = Pt(24)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        doc.add_paragraph()

    # Обрабатываем файлы в указанном порядке
    base_path = Path(config.get('base_path', '.'))

    for file_info in config['files']:
        file_path = base_path / file_info['path']

        print(f"📄 Обработка: {file_path}")

        if not file_path.exists():
            print(f"⚠️  Файл не найден: {file_path}")
            continue

        # Читаем и конвертируем файл
        md_content = read_md_file(file_path)
        md_to_docx_elements(doc, md_content, font_config)

        # Добавляем разрыв страницы между файлами (если указано)
        if file_info.get('page_break', True):
            doc.add_page_break()

    # Сохраняем документ
    doc.save(output_file)
    print(f"✅ DOCX успешно создан: {output_file}")


if __name__ == '__main__':
    generate_docx()
