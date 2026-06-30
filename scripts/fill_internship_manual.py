from __future__ import annotations

from pathlib import Path
import re
import textwrap

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "本科实习手册（新版） (1)..docx"
DIARY = ROOT / "docs" / "internship_diary.md"
OUTPUT = ROOT / "本科实习手册_已填实习日记.docx"


def read_diary_entries() -> list[tuple[str, str]]:
    text = DIARY.read_text(encoding="utf-8")
    pattern = re.compile(r"## (2026年\d+月\d+日)\s*\n\n(.*?)(?=\n## 2026年|\Z)", re.S)
    entries: list[tuple[str, str]] = []
    for date, body in pattern.findall(text):
        body = re.sub(r"\n{2,}", "\n", body.strip())
        body = body.replace("\n", " ")
        entries.append((date, body))
    return entries


def clear_cell(cell) -> None:
    for paragraph in cell.paragraphs:
        paragraph.clear()


def set_cell_text(cell, text: str, *, bold: bool = False, center: bool = False, size: int = 11) -> None:
    clear_cell(cell)
    paragraph = cell.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.LEFT
    run = paragraph.add_run(text)
    run.bold = bold
    run.font.name = "宋体"
    run.font.size = Pt(size)
    paragraph.paragraph_format.space_before = Pt(0)
    paragraph.paragraph_format.space_after = Pt(0)
    paragraph.paragraph_format.line_spacing = 1.0


def split_cn_text(text: str, width: int = 42) -> list[str]:
    # textwrap works acceptably for mixed Chinese/ASCII when replacing long whitespace first.
    text = re.sub(r"\s+", " ", text.strip())
    return textwrap.wrap(text, width=width, break_long_words=False, replace_whitespace=False)


def main() -> None:
    if not TEMPLATE.exists():
        raise FileNotFoundError(TEMPLATE)
    if not DIARY.exists():
        raise FileNotFoundError(DIARY)

    doc = Document(str(TEMPLATE))
    entries = read_diary_entries()

    if not doc.tables:
        raise RuntimeError("No table found in internship manual.")

    # The first large one-column table is the handwriting-style internship diary/report area.
    diary_table = doc.tables[0]
    row_index = 0

    def write_line(text: str = "", *, bold: bool = False, center: bool = False, size: int = 11) -> None:
        nonlocal row_index
        if row_index >= len(diary_table.rows):
            raise RuntimeError("Not enough blank rows in diary table.")
        cell = diary_table.rows[row_index].cells[0]
        set_cell_text(cell, text, bold=bold, center=center, size=size)
        row_index += 1

    write_line("实习日记", bold=True, center=True, size=14)
    write_line()

    for date, body in entries:
        write_line(date, bold=True, size=11)
        for line in split_cn_text(body, width=43):
            write_line("    " + line, size=10)
        write_line()

    # Add a short report placeholder section after the daily diary so the hand-book is not just blank.
    write_line("实习报告（简要总结）", bold=True, center=True, size=14)
    write_line("    本次实习完成了基于深度学习的交通标志识别与模型对比系统。系统使用 GTSRB 43 类交通标志数据集，", size=10)
    write_line("实现了 CNN baseline 和 MobileNetV2 改进模型训练，并通过 Streamlit Web 页面完成图片上传、预测", size=10)
    write_line("结果展示、指标对比、混淆矩阵展示和交通标志类别图鉴展示。通过本次实习，进一步理解了图像分类、", size=10)
    write_line("迁移学习、模型评估和智能应用系统封装的完整流程。", size=10)

    doc.save(str(OUTPUT))
    print(OUTPUT)


if __name__ == "__main__":
    main()
