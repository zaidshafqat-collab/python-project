"""Build docs/Project_Report.docx from docs/Project_Report.md."""

import re
from pathlib import Path

from docx import Document
from docx.enum.text import WD_BREAK
from docx.shared import Pt

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs" / "Project_Report.md"
TARGET = ROOT / "docs" / "Project_Report.docx"

INLINE = re.compile(r"(\*\*.*?\*\*|`.*?`)")
SEPARATOR = re.compile(r"^:?-{3,}:?$")
HEADING = re.compile(r"^(#{1,3})\s+(.*)$")


def add_inline(paragraph, text: str) -> None:
    for part in INLINE.split(text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            paragraph.add_run(part[2:-2]).bold = True
        elif part.startswith("`") and part.endswith("`"):
            run = paragraph.add_run(part[1:-1])
            run.font.name = "Consolas"
            run.font.size = Pt(9)
        else:
            paragraph.add_run(part.replace(r"\|", "|"))


def split_row(line: str) -> list[str]:
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|") and not line.endswith(r"\|"):
        line = line[:-1]
    cells: list[str] = []
    current: list[str] = []
    escaped = False
    for char in line:
        if escaped:
            current.append(char)
            escaped = False
        elif char == "\\":
            escaped = True
        elif char == "|":
            cells.append("".join(current).strip())
            current = []
        else:
            current.append(char)
    cells.append("".join(current).strip())
    return cells


def add_table(document, lines: list[str]) -> None:
    rows = [split_row(line) for line in lines]
    rows = [row for row in rows if not all(SEPARATOR.match(cell) for cell in row)]
    if not rows:
        return

    table = document.add_table(rows=0, cols=len(rows[0]))
    table.style = "Table Grid"
    for index, values in enumerate(rows):
        cells = table.add_row().cells
        for cell, value in zip(cells, values):
            paragraph = cell.paragraphs[0]
            add_inline(paragraph, value)
            if index == 0:
                for run in paragraph.runs:
                    run.bold = True


def build() -> None:
    document = Document()
    document.core_properties.title = "Contact Management System - PS 8"
    document.core_properties.author = "Zaid Shafqut (RU-26-02560)"

    footer = document.sections[0].footer.paragraphs[0]
    footer.text = "Contact Management System | Zaid Shafqut | RU-26-02560 | PS No. 8"

    lines = SOURCE.read_text(encoding="utf-8").splitlines()
    index = 0
    seen_title = False

    while index < len(lines):
        line = lines[index]
        stripped = line.strip()

        if not stripped:
            index += 1
            continue

        if stripped.startswith("```"):
            index += 1
            while index < len(lines) and not lines[index].strip().startswith("```"):
                paragraph = document.add_paragraph()
                paragraph.paragraph_format.space_after = Pt(0)
                run = paragraph.add_run(lines[index])
                run.font.name = "Consolas"
                run.font.size = Pt(8)
                index += 1
            index += 1
            continue

        if stripped.startswith("|"):
            table_lines: list[str] = []
            while index < len(lines) and lines[index].strip().startswith("|"):
                table_lines.append(lines[index])
                index += 1
            add_table(document, table_lines)
            continue

        heading = HEADING.match(stripped)
        if heading:
            level = len(heading.group(1))
            if level == 1 and not seen_title:
                document.add_heading(heading.group(2), level=0)
                seen_title = True
            else:
                if heading.group(2).startswith("Appendix A"):
                    document.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
                document.add_heading(heading.group(2), level=level)
            index += 1
            continue

        if stripped == "---":
            index += 1
            continue

        if stripped.startswith("- "):
            paragraph = document.add_paragraph(style="List Bullet")
            add_inline(paragraph, stripped[2:])
            index += 1
            continue

        numbered = re.match(r"^\d+\.\s+(.*)$", stripped)
        if numbered:
            paragraph = document.add_paragraph(style="List Number")
            add_inline(paragraph, numbered.group(1))
            index += 1
            continue

        paragraph = document.add_paragraph()
        joined = False
        while (
            index < len(lines)
            and lines[index].strip()
            and not lines[index].strip().startswith(("#", "|", "```", "- "))
            and not re.match(r"^\d+\.\s+", lines[index].strip())
            and lines[index].strip() != "---"
        ):
            if paragraph.runs:
                paragraph.add_run(" ")
            add_inline(paragraph, lines[index].strip())
            index += 1
            joined = True

        if not joined:
            index += 1

    document.save(TARGET)
    print(f"Written: {TARGET}")


if __name__ == "__main__":
    build()
