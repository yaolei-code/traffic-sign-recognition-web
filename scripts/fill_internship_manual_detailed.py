from __future__ import annotations

from pathlib import Path
import re
import textwrap

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Pt


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "本科实习手册（新版） (1)..docx"
DIARY = ROOT / "docs" / "internship_diary_detailed.md"
OUTPUT = ROOT / "本科实习手册_已填实习日记_详细版.docx"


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


def set_cell_text(cell, text: str, *, bold: bool = False, center: bool = False, size: int = 9) -> None:
    clear_cell(cell)
    paragraph = cell.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.LEFT
    paragraph.paragraph_format.space_before = Pt(0)
    paragraph.paragraph_format.space_after = Pt(0)
    paragraph.paragraph_format.line_spacing = 1.0

    run = paragraph.add_run(text)
    run.bold = bold
    run.font.name = "宋体"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
    run.font.size = Pt(size)


def display_width(text: str) -> int:
    width = 0
    for char in text:
        width += 1 if ord(char) < 128 else 2
    return width


def split_cn_text(text: str, width: int = 68) -> list[str]:
    text = re.sub(r"\s+", " ", text.strip())
    tokens = re.findall(r"[A-Za-z0-9_.+-]+|.", text)
    lines: list[str] = []
    current = ""
    for token in tokens:
        if token == " " and not current:
            continue
        candidate = current + token
        if current and display_width(candidate) > width:
            lines.append(current.strip())
            current = token.lstrip()
        else:
            current = candidate
    if current.strip():
        lines.append(current.strip())
    return lines


def main() -> None:
    if not TEMPLATE.exists():
        raise FileNotFoundError(TEMPLATE)
    if not DIARY.exists():
        raise FileNotFoundError(DIARY)

    doc = Document(str(TEMPLATE))
    entries = read_diary_entries()
    if not entries:
        raise RuntimeError("No diary entries found.")

    if not doc.tables:
        raise RuntimeError("No table found in internship manual.")

    diary_table = doc.tables[0]
    row_index = 0

    def write_line(text: str = "", *, bold: bool = False, center: bool = False, size: int = 9) -> None:
        nonlocal row_index
        if row_index >= len(diary_table.rows):
            raise RuntimeError(f"Not enough blank rows in diary table. Stopped at row {row_index}.")
        set_cell_text(diary_table.rows[row_index].cells[0], text, bold=bold, center=center, size=size)
        row_index += 1

    write_line("实习日记", bold=True, center=True, size=13)
    write_line()

    for date, body in entries:
        write_line(date, bold=True, size=10)
        for line in split_cn_text(body):
            write_line("    " + line, size=9)
        write_line()

    write_line("实习报告（简要总结）", bold=True, center=True, size=13)
    summary = (
        "本次实习完成了基于深度学习的交通标志识别与模型对比系统。系统基于 GTSRB 43 类交通标志数据集，"
        "实现了 CNN baseline 和 MobileNetV2 改进模型训练，并通过 Streamlit Web 页面完成图片上传、Top-3 预测、"
        "指标对比、混淆矩阵展示和交通标志类别图鉴展示。实验结果表明，MobileNetV2 相比 CNN baseline 在 Accuracy "
        "和 F1 等指标上有一定提升。通过本次实习，我进一步理解了图像分类、迁移学习、模型评估和智能应用系统封装的完整流程，"
        "也认识到模型能力与训练数据集范围密切相关。"
    )
    for line in split_cn_text(summary):
        write_line("    " + line, size=9)

    doc.save(str(OUTPUT))
    print(OUTPUT)
    print(f"used_rows={row_index}")
    print(f"total_rows={len(diary_table.rows)}")


if __name__ == "__main__":
    main()
