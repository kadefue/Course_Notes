"""Render Assignment 2's Markdown source using the course PDF builder."""

import re
from pathlib import Path

from pdf_builder import PDFBuilder, MARGIN_LEFT


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "AGE 418" / "Assignment 2026-2027" / "Assignment 2.md"
OUTPUT = SOURCE.with_suffix(".pdf")


class Assignment2PDF(PDFBuilder):
    def start_page(self):
        super().start_page()
        self.cur_cmds = [
            command.replace("Practical Assignment 1", "Practical Assignment 2")
            for command in self.cur_cmds
        ]

    def finalize(self):
        pages = super().finalize()
        for page in pages:
            for i, command in enumerate(page):
                page[i] = command.replace(
                    "Practical Assignment 1", "Practical Assignment 2"
                ).replace("Deadline: 8 December 2026", "Deadline: 29 December 2026")
        return pages


def plain_text(text):
    text = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", text)
    return text.replace("**", "").replace("`", "").replace("²", "2")


def main():
    builder = Assignment2PDF(ROOT / "SUA.png")
    builder.cur_cmds.append(
        f"q 42 0 0 42 {MARGIN_LEFT} {builder.y - 42} cm /ImLogo Do Q"
    )
    builder.y -= 52
    for line in SOURCE.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith(("<", "**PDF Version:**")):
            continue
        if line.startswith("## ") and re.match(r"## \d+\.", line):
            builder.add_h2(plain_text(line[3:]))
        elif line.startswith("#"):
            builder.add_paragraph(plain_text(line.lstrip("# ").strip()))
        elif match := re.match(r"(\d+)\. (.*)", line):
            builder.add_numbered(match.group(1) + ".", plain_text(match.group(2)))
        else:
            builder.add_paragraph(plain_text(line))
    OUTPUT.write_bytes(builder.build_pdf_bytes())
    print(f"Generated {OUTPUT} ({len(builder.pages)} pages)")


if __name__ == "__main__":
    main()
