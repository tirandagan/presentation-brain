#!/usr/bin/env python3
"""Developer-only generator for tests/fixtures/sample-deck.pptx.

Requires python-pptx (not needed at runtime: the importer reads .pptx with the
standard library). The committed .pptx is the fixture; rerun this only to change it.
The content is synthetic (a fictional company) and intentionally contains issues
the critique scorer must catch: a 6-bullet agenda, a text-dense slide, an image
without alt text, a 93%-nonverbal myth in the notes, and a 'Questions?' closing slide.
"""
from __future__ import annotations

import struct
import sys
import zlib
from io import BytesIO
from pathlib import Path


def tiny_png() -> bytes:
    def chunk(kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    raw = b"".join(b"\x00" + b"\x2a\x6f\xb0" * 8 for _ in range(8))
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 8, 8, 8, 2, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b"")


def main() -> int:
    try:
        from pptx import Presentation
        from pptx.chart.data import CategoryChartData
        from pptx.enum.chart import XL_CHART_TYPE
        from pptx.util import Inches
    except ImportError:
        print("python-pptx is required to regenerate this fixture", file=sys.stderr)
        return 2
    prs = Presentation()
    title_layout, content_layout, title_only = prs.slide_layouts[0], prs.slide_layouts[1], prs.slide_layouts[5]

    def notes(slide, text: str) -> None:
        slide.notes_slide.notes_text_frame.text = text

    s = prs.slides.add_slide(title_layout)
    s.shapes.title.text = "Why New Users Leave in Week One"
    s.placeholders[1].text = "Northwind Notes growth review"
    notes(s, "By the end of this talk you will know why one in three new users leaves before day eight, and three fixes we can ship.")

    s = prs.slides.add_slide(content_layout)
    s.shapes.title.text = "Agenda"
    body = s.placeholders[1].text_frame
    body.text = "Context"
    for item in ["Retention data", "Interview themes", "Customer story", "Three fixes", "Decision"]:
        body.add_paragraph().text = item
    notes(s, "Quick map of the talk.")

    s = prs.slides.add_slide(title_only)
    s.shapes.title.text = "Retention"
    s.shapes.add_picture(BytesIO(tiny_png()), Inches(1), Inches(2), Inches(3), Inches(3))
    notes(s, "Remember that 93% of communication is nonverbal, so watch my energy here. Day one looks healthy, then the curve falls.")

    s = prs.slides.add_slide(title_only)
    s.shapes.title.text = "Week-one retention fell from 62% to 41% after the redesign"
    data = CategoryChartData()
    data.categories = ["Day 1", "Day 3", "Day 5", "Day 7"]
    data.add_series("Retention %", (88, 80, 55, 41))
    s.shapes.add_chart(XL_CHART_TYPE.LINE, Inches(1), Inches(1.8), Inches(8), Inches(4.5), data)
    notes(s, "The cliff sits between day four and day seven. Users who start from a blank page leave at twice the rate.")

    s = prs.slides.add_slide(content_layout)
    s.shapes.title.text = "What departing users told us in twenty-four interviews"
    s.placeholders[1].text_frame.text = (
        "The empty workspace felt like homework and people did not know what a good first note looked like. "
        "The folder model asks people to organise before they have anything to organise. "
        "Search returned nothing useful until users had dozens of notes, so the feature we advertise most felt broken in week one."
    )
    notes(s, "Three themes, all about the first session.")

    s = prs.slides.add_slide(content_layout)
    s.shapes.title.text = "Three fixes we can ship this quarter"
    body = s.placeholders[1].text_frame
    body.text = "Starter templates instead of a blank page"
    body.add_paragraph().text = "No folders until ten notes"
    body.add_paragraph().text = "Seeded search from day one"
    pic = s.shapes.add_picture(BytesIO(tiny_png()), Inches(7), Inches(4.5), Inches(1.5), Inches(1.5))
    pic._element.nvPicPr.cNvPr.set("descr", "Mock-up of the starter template picker")
    notes(s, "Each change is small and can ship behind a flag.")

    s = prs.slides.add_slide(title_only)
    s.shapes.title.text = "Approve the three fixes for Q3"
    notes(s, "Ask for the decision. We will report the new week-one curve at the next review.")

    s = prs.slides.add_slide(title_only)
    s.shapes.title.text = "Questions?"

    out = Path(__file__).resolve().parent / "sample-deck.pptx"
    prs.save(out)
    print(f"wrote {out.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
