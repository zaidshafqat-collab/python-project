"""Build docs/Project_Report.pdf from docs/Project_Report.md."""

from pathlib import Path

import markdown
import pymupdf

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs" / "Project_Report.md"
TARGET = ROOT / "docs" / "Project_Report.pdf"

CSS = """
body { font-family: "Helvetica"; font-size: 10pt; color: #111111; }
h1 { font-size: 20pt; margin-bottom: 8pt; color: #17365d; }
h2 { font-size: 14pt; margin-top: 16pt; margin-bottom: 6pt; color: #17365d; }
h3 { font-size: 11.5pt; margin-top: 12pt; }
p { margin-top: 4pt; margin-bottom: 4pt; }
li { margin-bottom: 2pt; }
table { border-collapse: collapse; width: 100%; margin-top: 8pt; margin-bottom: 8pt; }
th, td { border: 0.5pt solid #888888; padding: 3pt 5pt; font-size: 8.5pt; }
th { background-color: #e8eef7; }
pre { background-color: #f3f3f3; font-family: "Courier"; font-size: 7pt;
      margin-top: 6pt; margin-bottom: 6pt; }
code { font-family: "Courier"; font-size: 8.5pt; }
pre code { font-size: 7pt; }
a { color: #17365d; }
"""


def build() -> None:
    html = markdown.markdown(
        SOURCE.read_text(encoding="utf-8"), extensions=["tables", "fenced_code"]
    )
    html = html.replace("\u2014", "-").replace("\u2013", "-")
    story = pymupdf.Story(html=html, user_css=CSS)

    writer = pymupdf.DocumentWriter(str(TARGET))
    page_rect = pymupdf.paper_rect("a4")
    text_rect = pymupdf.Rect(45, 45, page_rect.width - 45, page_rect.height - 55)

    while True:
        device = writer.begin_page(page_rect)
        more, _ = story.place(text_rect)
        story.draw(device)
        writer.end_page()
        if not more:
            break
    writer.close()

    document = pymupdf.open(TARGET)
    footer = "Contact Management System | Zaid Shafqut | RU-26-02560 | PS 8"
    for number, page in enumerate(document, start=1):
        page.insert_text(
            (45, page.rect.height - 25), footer, fontsize=7, color=(0.4, 0.4, 0.4)
        )
        page.insert_text(
            (page.rect.width - 75, page.rect.height - 25),
            f"Page {number}",
            fontsize=7,
            color=(0.4, 0.4, 0.4),
        )
    document.saveIncr()
    document.close()
    print(f"Written: {TARGET}")


if __name__ == "__main__":
    build()
