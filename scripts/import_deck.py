#!/usr/bin/env python3
"""Import a deck and its talk track into the normalized presentation model.

Supported decks: PowerPoint .pptx (read with zipfile + XML, no third-party
packages) and Markdown slide decks (.md, Marp / reveal.js style, with slides split
on '---' lines or on '#'/'##' headings and speaker notes in HTML comments or
'Note:' blocks). The optional talk track is Markdown or plain text whose headings
are modules; tag a heading [core], [support], or [optional] for cut planning,
and [intro] or [close] to mark the opening and closing sections for the time
split. Without a talk track, speaker notes become the talk track, and the same
tags work inside a slide's notes.

Output: presentation-brain.presentation.v1 JSON (see
references/schemas/presentation.schema.json). Offline only: remote URLs are
refused and no credentials are ever requested.

Usage:
  python3 scripts/import_deck.py --deck deck.pptx [--talk-track talk.md] [--out presentation.json]
"""
from __future__ import annotations

import argparse
import posixpath
import re
import sys
import zipfile
from pathlib import Path
from typing import Any
from xml.etree import ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parent))
import presentation_adapter as pa  # noqa: E402

NS = {
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "rel": "http://schemas.openxmlformats.org/package/2006/relationships",
}
R_ID = "{%s}id" % NS["r"]
CHART_URI = "http://schemas.openxmlformats.org/drawingml/2006/chart"
TABLE_URI = "http://schemas.openxmlformats.org/drawingml/2006/table"
NOTES_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/notesSlide"
DIAGRAM_DATA_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/diagramData"
TITLE_TYPES = {"title", "ctrTitle"}
SKIP_NOTE_TYPES = {"sldNum", "sldImg", "hdr", "ftr", "dt"}
MAX_ZIP_ENTRIES = 5000
MAX_UNCOMPRESSED = 300 * 1024 * 1024
TAG_RE = re.compile(r"\[(core|support|optional)\]", re.I)
ROLE_RE = re.compile(r"\[(intro|opening|close|closing)\]", re.I)
ROLE_NAMES = {"intro": "intro", "opening": "intro", "close": "close", "closing": "close"}


# ---------------------------------------------------------------- PPTX

def _xml(zf: zipfile.ZipFile, name: str) -> ET.Element:
    try:
        data = zf.read(name)
    except KeyError as exc:
        raise pa.AdapterError(f"pptx is missing part: {name}") from exc
    if b"<!DOCTYPE" in data[:2048]:
        raise pa.AdapterError(f"pptx part declares a DTD, refusing to parse: {name}")
    try:
        return ET.fromstring(data)
    except ET.ParseError as exc:
        raise pa.AdapterError(f"pptx part is not valid XML: {name}") from exc


def _rels(zf: zipfile.ZipFile, part: str) -> dict[str, dict[str, str]]:
    folder, name = posixpath.split(part)
    rels_name = posixpath.join(folder, "_rels", name + ".rels")
    if rels_name not in zf.namelist():
        return {}
    root = _xml(zf, rels_name)
    out = {}
    for rel in root.findall("rel:Relationship", NS):
        target = rel.get("Target", "")
        resolved = posixpath.normpath(posixpath.join(folder, target)) if rel.get("TargetMode") != "External" else target
        out[rel.get("Id", "")] = {"type": rel.get("Type", ""), "target": resolved}
    return out


def _placeholder_type(shape: ET.Element) -> str | None:
    ph = shape.find(".//p:nvPr/p:ph", NS)
    if ph is None:
        return None
    return ph.get("type", "body")


def _paragraphs(shape: ET.Element) -> list[tuple[str, int]]:
    out = []
    for para in shape.findall(".//a:p", NS):
        text = "".join(t.text or "" for t in para.findall(".//a:t", NS)).strip()
        if text:
            ppr = para.find("a:pPr", NS)
            level = int(ppr.get("lvl", "0")) if ppr is not None else 0
            out.append((text, level))
    return out


def _max_group(levels: list[int]) -> int:
    best = run = 0
    previous = None
    for level in levels:
        run = run + 1 if level == previous else 1
        previous = level
        best = max(best, run)
    return best


def import_pptx(path: Path) -> dict[str, Any]:
    if not zipfile.is_zipfile(path):
        raise pa.AdapterError(f"not a valid .pptx (zip) file: {path.name}")
    with zipfile.ZipFile(path) as zf:
        infos = zf.infolist()
        if len(infos) > MAX_ZIP_ENTRIES or sum(i.file_size for i in infos) > MAX_UNCOMPRESSED:
            raise pa.AdapterError(f"pptx exceeds safe unpacked size limits: {path.name}")
        names = set(zf.namelist())
        if "ppt/presentation.xml" not in names:
            raise pa.AdapterError(f"not a PowerPoint deck (missing ppt/presentation.xml): {path.name}")
        pres = _xml(zf, "ppt/presentation.xml")
        pres_rels = _rels(zf, "ppt/presentation.xml")
        slide_parts = []
        for sld in pres.findall("p:sldIdLst/p:sldId", NS):
            rel = pres_rels.get(sld.get(R_ID, ""))
            if rel and rel["target"] in names:
                slide_parts.append(rel["target"])
        if not slide_parts:
            raise pa.AdapterError(f"deck has no slides: {path.name}")
        slides = []
        for number, part in enumerate(slide_parts, start=1):
            root = _xml(zf, part)
            title = ""
            body: list[str] = []
            levels: list[int] = []
            for shape in root.iter("{%s}sp" % NS["p"]):
                ph_type = _placeholder_type(shape)
                paras = _paragraphs(shape)
                if not paras:
                    continue
                if ph_type in TITLE_TYPES and not title:
                    title = " ".join(text for text, _ in paras)
                    continue
                for text, level in paras:
                    body.append(text)
                    if ph_type is not None:
                        levels.append(level)
            tables = 0
            charts = 0
            for frame in root.iter("{%s}graphicFrame" % NS["p"]):
                data = frame.find(".//a:graphicData", NS)
                uri = data.get("uri", "") if data is not None else ""
                if uri == CHART_URI:
                    charts += 1
                elif uri == TABLE_URI:
                    tables += 1
                    body.extend(t.text.strip() for t in frame.findall(".//a:t", NS) if t.text and t.text.strip())
            slide_rels = _rels(zf, part)
            for rel in slide_rels.values():
                if rel["type"] == DIAGRAM_DATA_REL and rel["target"] in names:
                    droot = _xml(zf, rel["target"])
                    body.extend(t.text.strip() for t in droot.iter("{%s}t" % NS["a"]) if t.text and t.text.strip())
            images = []
            for pic in root.iter("{%s}pic" % NS["p"]):
                c_nv = pic.find("p:nvPicPr/p:cNvPr", NS)
                images.append({"alt": (c_nv.get("descr", "") if c_nv is not None else "").strip()})
            notes = ""
            for rel in slide_rels.values():
                if rel["type"] == NOTES_REL and rel["target"] in names:
                    nroot = _xml(zf, rel["target"])
                    chunks = []
                    for shape in nroot.iter("{%s}sp" % NS["p"]):
                        if _placeholder_type(shape) in SKIP_NOTE_TYPES:
                            continue
                        chunks.extend(text for text, _ in _paragraphs(shape))
                    notes = "\n".join(chunks)
            slides.append(_slide(number, title, body, levels, notes, images, charts, tables))
    return {"format": "pptx", "slides": slides}


# ---------------------------------------------------------------- Markdown

HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
BULLET_RE = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$")
IMAGE_RE = re.compile(r"!\[([^\]]*)\]\(([^)]*)\)")
COMMENT_RE = re.compile(r"<!--(.*?)-->", re.S)
TABLE_RULE_RE = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$")
CHART_HINT_RE = re.compile(r"\b(chart|graph|plot|histogram|scatter|sparkline)\b", re.I)
CHART_FENCE_RE = re.compile(r"^\s*(```|~~~)\s*(mermaid|vega|vega-lite|chart|plotly)\b", re.I | re.M)
NOTE_START_RE = re.compile(r"^(?:Note|Notes|Speaker notes)\s*:\s*(.*)$", re.I)


def _strip_front_matter(text: str) -> str:
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        if end != -1:
            block = text[4:end]
            if block.strip() and not any(line.startswith("#") for line in block.splitlines()) and ":" in block:
                return text[end + 4 :].lstrip("\n")
    return text


def _split_markdown_slides(text: str) -> list[str]:
    text = _strip_front_matter(text.replace("\r\n", "\n"))
    if re.search(r"^---\s*$", text, re.M):
        parts = re.split(r"^---\s*$", text, flags=re.M)
    else:
        parts = re.split(r"^(?=#{1,2}\s)", text, flags=re.M)
    return [p for p in (part.strip("\n") for part in parts) if p.strip()]


def _markdown_slide(number: int, raw: str) -> dict[str, Any]:
    notes_parts = [c.strip() for c in COMMENT_RE.findall(raw) if c.strip()]
    raw = COMMENT_RE.sub("", raw)
    title = ""
    body: list[str] = []
    levels: list[int] = []
    images = [{"alt": alt.strip()} for alt, _ in IMAGE_RE.findall(raw)]
    in_notes = False
    for line in raw.splitlines():
        if in_notes:
            notes_parts.append(line.strip())
            continue
        note_match = NOTE_START_RE.match(line.strip())
        if note_match:
            in_notes = True
            if note_match.group(1):
                notes_parts.append(note_match.group(1).strip())
            continue
        heading = HEADING_RE.match(line)
        if heading and not title:
            title = heading.group(2).strip()
            continue
        stripped = IMAGE_RE.sub("", line).strip()
        if not stripped:
            continue
        bullet = BULLET_RE.match(line)
        if bullet:
            body.append(bullet.group(3).strip())
            levels.append(len(bullet.group(1).expandtabs(4)) // 2)
        else:
            body.append(re.sub(r"[*_`>#]", "", stripped).strip())
    notes = "\n".join(p for p in notes_parts if p)
    tables = sum(1 for line in raw.splitlines() if TABLE_RULE_RE.match(line))
    image_charts = sum(1 for alt, target in IMAGE_RE.findall(raw) if CHART_HINT_RE.search(f"{alt} {target}"))
    charts = image_charts + len(CHART_FENCE_RE.findall(raw))
    return _slide(number, title, body, levels, notes, images, charts=charts, tables=tables)


def import_markdown_deck(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8", errors="replace")
    raw_slides = _split_markdown_slides(text)
    if not raw_slides:
        raise pa.AdapterError(f"markdown deck has no slides: {path.name}")
    return {"format": "markdown", "slides": [_markdown_slide(i, raw) for i, raw in enumerate(raw_slides, start=1)]}


# ---------------------------------------------------------------- shared

def _slide(number: int, title: str, body: list[str], levels: list[int], notes: str,
           images: list[dict[str, str]], charts: int, tables: int) -> dict[str, Any]:
    return {
        "n": number,
        "title": title,
        "body": body,
        "bullets": len(levels),
        "max_bullet_group": _max_group(levels),
        "words_on_screen": pa.word_count(" ".join([title, *body])),
        "notes": notes,
        "notes_words": pa.word_count(notes),
        "images": images,
        "charts": charts,
        "tables": tables,
    }


def parse_talk_track(text: str) -> list[dict[str, Any]]:
    sections: list[dict[str, Any]] = []
    current: dict[str, Any] | None = None
    lines: list[str] = []

    def close() -> None:
        if current is not None:
            current["text"] = "\n".join(lines).strip()
            current["words"] = pa.word_count(current["text"])
            sections.append(current)

    for line in COMMENT_RE.sub("", text.replace("\r\n", "\n")).splitlines():
        heading = HEADING_RE.match(line)
        if heading:
            close()
            raw_title = heading.group(2)
            tag_match = TAG_RE.search(raw_title)
            role_match = ROLE_RE.search(raw_title)
            current = {"title": ROLE_RE.sub("", TAG_RE.sub("", raw_title)).strip(),
                       "tag": tag_match.group(1).lower() if tag_match else None,
                       "role": ROLE_NAMES[role_match.group(1).lower()] if role_match else None}
            lines = []
            continue
        if current is None:
            if not line.strip():
                continue
            current = {"title": "Talk track", "tag": None, "role": None}
            lines = []
        lines.append(line)
    close()
    sections = [s for s in sections if s["words"] or s["title"] != "Talk track"]
    for index, section in enumerate(sections, start=1):
        section["n"] = index
        if section["tag"] is None:
            section["tag"] = "core" if index in (1, len(sections)) else "support"
            section["tag_source"] = "default"
        else:
            section["tag_source"] = "explicit"
        if section["role"] is None:
            section.pop("role")
    return sections


def talk_track_from_notes(slides: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """One section per slide with notes. [core]/[support]/[optional] and [intro]/[close] tags in the notes are honored."""
    noted = [s for s in slides if s["notes_words"]]
    sections = []
    for index, slide in enumerate(noted, start=1):
        tag_match = TAG_RE.search(slide["notes"])
        role_match = ROLE_RE.search(slide["notes"])
        text = ROLE_RE.sub("", TAG_RE.sub("", slide["notes"])).strip()
        section = {
            "n": index,
            "title": slide["title"] or f"Slide {slide['n']}",
            "tag": tag_match.group(1).lower() if tag_match else ("core" if index in (1, len(noted)) else "support"),
            "tag_source": "explicit" if tag_match else "default",
            "text": text,
            "words": pa.word_count(text),
            "slide": slide["n"],
        }
        if role_match:
            section["role"] = ROLE_NAMES[role_match.group(1).lower()]
        sections.append(section)
    return sections


def build_presentation(deck_value: str, talk_value: str | None = None) -> dict[str, Any]:
    deck_path = pa.local_file(deck_value, pa.MAX_DECK_BYTES)
    suffix = deck_path.suffix.lower()
    if suffix == ".pptx":
        deck = import_pptx(deck_path)
    elif suffix in {".md", ".markdown"}:
        deck = import_markdown_deck(deck_path)
    else:
        raise pa.AdapterError(
            f"unsupported deck format '{suffix or 'none'}': use .pptx or Markdown (.md); "
            "export Keynote or Google Slides to .pptx first"
        )
    deck["source"] = {"name": deck_path.name, "sha256": pa.sha256_file(deck_path)}
    deck["slide_count"] = len(deck["slides"])
    if talk_value:
        talk_path = pa.local_file(talk_value, pa.MAX_TEXT_BYTES)
        if talk_path.suffix.lower() not in {".md", ".markdown", ".txt"}:
            raise pa.AdapterError(f"unsupported talk-track format '{talk_path.suffix}': use .md or .txt")
        sections = parse_talk_track(talk_path.read_text(encoding="utf-8", errors="replace"))
        if not sections:
            raise pa.AdapterError(f"talk track has no text: {talk_path.name}")
        talk = {"source": {"name": talk_path.name, "sha256": pa.sha256_file(talk_path), "kind": "talk-track"}}
    else:
        sections = talk_track_from_notes(deck["slides"])
        talk = {"source": {"name": deck_path.name, "sha256": deck["source"]["sha256"], "kind": "speaker-notes"}}
    talk["sections"] = sections
    talk["total_words"] = sum(s["words"] for s in sections)
    return {"schema": "presentation-brain.presentation.v1", "deck": deck, "talk_track": talk}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Import a deck (.pptx or .md) and optional talk track into presentation JSON.")
    parser.add_argument("--deck", required=True, help="local .pptx or .md deck")
    parser.add_argument("--talk-track", help="local .md or .txt talk track; defaults to speaker notes")
    parser.add_argument("--out", help="write JSON here instead of stdout")
    args = parser.parse_args(argv)
    try:
        presentation = build_presentation(args.deck, args.talk_track)
    except pa.AdapterError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    pa.write_output(pa.dump_json(presentation), args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
