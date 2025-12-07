"""
Скрипт для объединения MD файлов в один DOCX документ.
"""
import os
import json
import re
import logging
from pathlib import Path
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
import markdown
from bs4 import BeautifulSoup
from datetime import datetime

# Константа для отступа вложенного списка

LIST_INDENT_INCREMENT = Inches(0.5)

# Настройка логирования

logging.basicConfig(
    level=logging.INFO,
    format='%(message)s',
    handlers=[
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Главная функция
def generate_docx():
    start_time = datetime.now()
    print(f"{'=' * 60}\Генерация документа\n{'=' * 60}")

    try:
        config = load_config()
        output_prefix = config.get('output_prefix', 'TechDoc')
        timestamp = datetime.now().strftime('%d.%m.%Y_%H.%M.%S')
        output_file = f'{output_prefix}_{timestamp}.docx'
        doc = Document()
        # Титульный лист

        if 'title' in config:
            title = doc.add_heading(config['title'], 0)

            heading_cfg = config.get('headings', {})
            h1_cfg = heading_cfg.get('h1', {})
            combined_cfg = heading_cfg.copy()
            combined_cfg.update(h1_cfg)

            for run in title.runs:
                apply_font_and_format(run, None, combined_cfg)
                run.font.size = Pt(24)

            apply_font_and_format(None, title, combined_cfg)

            title.alignment = WD_ALIGN_PARAGRAPH.CENTER
            doc.add_paragraph()

        base_path = Path(config.get('base_path', 'docs'))
        files_list = config.get('files', [])

        for idx, file_item in enumerate(files_list, 1):
            f_path = file_item['path'] if isinstance(file_item, dict) else file_item
            page_break = file_item.get('page_break', False) if isinstance(file_item, dict) else False

            full_path = base_path / f_path
            print(f"[{idx}/{len(files_list)}] Обработка: {f_path}")

            if not full_path.exists():
                logger.warning(f"Файл не найден: {full_path}")
                continue

            md_to_docx_elements(doc, read_md_file(full_path), config)
            if page_break: doc.add_page_break()

        doc.save(output_file)
        #Название документа
        elapsed = (datetime.now() - start_time).total_seconds()
        print(
            f"\n{'=' * 60}\nDOCX Создан: {output_file}\nРазмер: {os.path.getsize(output_file) / 1024:.2f} KB\nВремя: {elapsed:.2f} сек\n{'=' * 60}")

    except Exception as e:
        logger.error(f"Критическая ошибка: {e}")
        exit(1)

# Вспомогательные функции для стилизации /обработка цвета в конфиге/

def hex_to_rgb(hex_color):
    """Преобразует HEX (#333333) в кортеж RGB"""
    if not hex_color or not hex_color.startswith('#'):
        return RGBColor(0, 0, 0)
    try:
        return RGBColor(*tuple(int(hex_color.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)))
    except:
        return RGBColor(0, 0, 0)

# Выравнивание

def get_alignment(align_str):
    align_map = {
        'left': WD_ALIGN_PARAGRAPH.LEFT,
        'center': WD_ALIGN_PARAGRAPH.CENTER,
        'right': WD_ALIGN_PARAGRAPH.RIGHT,
        'justify': WD_ALIGN_PARAGRAPH.JUSTIFY
    }
    return align_map.get(align_str.lower(), WD_ALIGN_PARAGRAPH.LEFT)

# Шрифты

def apply_font_and_format(run, para, cfg):

    if run is not None:
        if 'font_family' in cfg:
            run.font.name = cfg['font_family']
        if 'font_size' in cfg:
            run.font.size = Pt(cfg['font_size'])
        if 'bold' in cfg:
            run.font.bold = cfg['bold']
        if 'color' in cfg:
            run.font.color.rgb = hex_to_rgb(cfg['color'])

    if para is not None:
        if 'alignment' in cfg:
            para.alignment = get_alignment(cfg['alignment'])
        if 'space_before' in cfg:
            para.paragraph_format.space_before = Pt(cfg['space_before'])
        if 'space_after' in cfg:
            para.paragraph_format.space_after = Pt(cfg['space_after'])
        if 'line_spacing' in cfg:
            para.paragraph_format.line_spacing = cfg['line_spacing']
        if 'spacing_after' in cfg:
            para.paragraph_format.space_after = Pt(cfg['spacing_after'])
        elif 'paragraph_spacing_after' in cfg:
            para.paragraph_format.space_after = Pt(cfg['paragraph_spacing_after'])


# Удаление управляющих символов

def clean_text(text):

    if not text: return ''
    cleaned_text = re.sub(r'[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]', '', text)
    return cleaned_text

# Загрузка конфига

def load_config(config_path='config.json'):
    with open(config_path, 'r', encoding='utf-8') as f:
        return json.load(f)

# Чтение файлов

def read_md_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()

#  Применяет стили из конфига

def add_heading(doc, text, level, config):
    heading_cfg = config.get('headings', {})
    level_key = f'h{level}' if level <= 4 else 'h4'
    specific_cfg = heading_cfg.get(level_key, {})

    combined_cfg = heading_cfg.copy()
    combined_cfg.update(specific_cfg)

    text = clean_text(text)
    heading = doc.add_heading(text, level=level)

    for run in heading.runs:
        apply_font_and_format(run, None, combined_cfg)

    apply_font_and_format(None, heading, combined_cfg)

# Добавляет текст

def add_paragraph(doc, text, config, is_code=False):
    text = clean_text(text)
    para = doc.add_paragraph()
    run = para.add_run(text)

    if is_code:
        cfg = config.get('code', {})
        apply_font_and_format(run, para, cfg)
        if 'left_indent_inches' in cfg:
            para.paragraph_format.left_indent = Inches(cfg['left_indent_inches'])
        if 'right_indent_inches' in cfg:
            para.paragraph_format.right_indent = Inches(cfg['right_indent_inches'])
    else:
        cfg = config.get('text', {})
        apply_font_and_format(run, para, cfg)


# Поддержка вложенных списков

def extract_li_text(li_element):
    text_content = ''.join([item.string if item.string else '' for item in li_element.contents])
    return clean_text(text_content).strip()


def process_list_element(doc, element, config, level=0):
    list_cfg = config.get('lists', {})
    is_bullet = (element.name == 'ul')
    style_name = 'List Bullet' if is_bullet else 'List Number'

    for li in element.find_all('li', recursive=False):
        text = extract_li_text(li)

        if text:
            para = doc.add_paragraph(text, style=style_name)
            para.paragraph_format.left_indent = LIST_INDENT_INCREMENT * (level + 1)
            for run in para.runs:
                apply_font_and_format(run, None, list_cfg)
            apply_font_and_format(None, para, list_cfg)
        nested_lists = li.find_all(['ul', 'ol'], recursive=False)
        for nested_list in nested_lists:
            process_list_element(doc, nested_list, config, level + 1)

# Поддержка таблиц
def add_table(doc, table_element, config):
    table_cfg = config.get('tables', {})
    rows = table_element.find_all('tr')
    if not rows: return

    max_cols = max(len(row.find_all(['th', 'td'])) for row in rows)
    table = doc.add_table(rows=len(rows), cols=max_cols)
    table.style = table_cfg.get('style', 'Light Grid Accent 1')

    for i, row in enumerate(rows):
        cells = row.find_all(['th', 'td'])
        for j, cell in enumerate(cells):
            if j >= max_cols: continue

            table_cell = table.rows[i].cells[j]
            text = clean_text(cell.get_text().strip())

            paragraph = table_cell.paragraphs[0]
            paragraph.text = text

            run = paragraph.runs[0] if paragraph.runs else paragraph.add_run('')

            is_header = (cell.name == 'th')

            if is_header:
                align = table_cfg.get('header_alignment', 'center')
                bold = table_cfg.get('header_bold', True)
            else:
                align = table_cfg.get('cell_alignment', 'left')
                bold = False

            if 'font_family' in table_cfg:
                run.font.name = table_cfg['font_family']
            if 'font_size' in table_cfg:
                run.font.size = Pt(table_cfg['font_size'])
            run.font.bold = bold

            paragraph.alignment = get_alignment(align)

    doc.add_paragraph()

# Парсит MD и добавляет элементы в DOC, используя config для оформления

def md_to_docx_elements(doc, md_text, config):
    html = markdown.markdown(md_text, extensions=['extra', 'codehilite', 'tables'])
    soup = BeautifulSoup(html, 'html.parser')

    for element in soup.find_all(recursive=False):

        if element.name in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
            add_heading(doc, element.get_text(), int(element.name[1]), config)

        elif element.name == 'p':
            if element.get_text().strip(): add_paragraph(doc, element.get_text(), config)

        elif element.name == 'pre':
            code_text = clean_text(element.get_text())
            for line in code_text.split('\n'):
                add_paragraph(doc, line, config, is_code=True)

        elif element.name in ['ul', 'ol']:
            process_list_element(doc, element, config, level=0)

        elif element.name == 'table':
            add_table(doc, element, config)

        elif element.name == 'hr':
            doc.add_paragraph('_' * 50)


if __name__ == '__main__':
    generate_docx()