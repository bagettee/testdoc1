import markdown
from pdfkit import from_string as html_to_pdf


def convert_md_to_pdf(adspirin_techdoc_final):
    with open(adspirin_techdoc_final, 'r', encoding='utf-8') as file:
        text = file.read()

    html_text = markdown.markdown(text)
    output_filename = f"{adspirin_techdoc_final[:-3]}.pdf"

    try:
        html_to_pdf(html_text, output_filename)
        print(f"Успешно экспортирован {output_filename}")
    except Exception as e:
        print("Ошибка:", str(e))

convert_md_to_pdf('adspirin_techdoc_final.md')