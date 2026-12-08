#!/usr/bin/env python3
"""Scan slide text, speaker notes, and talk tracks for presentation myths.

Uses references/myth-registry.json, which mirrors the sourced registry in the
"Presentation Myths and Folklore" note. Matching is per sentence, so a pattern
with a context rule (for example "attention" plus "10 minutes") fires only when
both appear in the same sentence.

Usage:
  python3 scripts/scan_myths.py --presentation presentation.json [--out myths.json]
  python3 scripts/scan_myths.py --text-file talk.md
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any, Iterable

sys.path.insert(0, str(Path(__file__).resolve().parent))
import presentation_adapter as pa  # noqa: E402

SENTENCE_RE = re.compile(r"(?<=[.!?])\s+|\n+")


def load_registry(path: Path | None = None) -> list[dict[str, Any]]:
    data = pa.load_json(path or pa.MYTH_REGISTRY_PATH)
    myths = data.get("myths", [])
    for myth in myths:
        for rule in myth["detect"]:
            rule["_re"] = re.compile(rule["pattern"], re.I)
            rule["_ctx"] = re.compile(rule["context"], re.I) if rule.get("context") else None
    return myths


def text_chunks(presentation: dict[str, Any]) -> Iterable[tuple[str, str]]:
    """Yield (location, text) for every slide, its notes, and every talk-track section."""
    for slide in presentation.get("deck", {}).get("slides", []):
        on_screen = "\n".join([slide.get("title", ""), *slide.get("body", [])]).strip()
        if on_screen:
            yield f"slide {slide['n']}", on_screen
        if slide.get("notes"):
            yield f"slide {slide['n']} notes", slide["notes"]
    talk = presentation.get("talk_track", {})
    if talk.get("source", {}).get("kind") == "talk-track":
        for section in talk.get("sections", []):
            yield f"talk track section {section['n']} ({section['title']})", section.get("text", "")


def scan_text(location: str, text: str, myths: list[dict[str, Any]]) -> list[dict[str, Any]]:
    hits = []
    for sentence in (s.strip() for s in SENTENCE_RE.split(text or "")):
        if not sentence:
            continue
        for myth in myths:
            for rule in myth["detect"]:
                if rule["_re"].search(sentence) and (rule["_ctx"] is None or rule["_ctx"].search(sentence)):
                    hits.append({
                        "myth_id": myth["id"],
                        "myth": myth["myth"],
                        "tag": myth["tag"],
                        "location": location,
                        "excerpt": sentence[:220],
                        "evidence": myth["evidence"],
                        "replacement": myth["replacement"],
                        "sources": list(myth["sources"]),
                    })
                    break
    return hits


def scan_presentation(presentation: dict[str, Any], myths: list[dict[str, Any]] | None = None) -> list[dict[str, Any]]:
    myths = myths if myths is not None else load_registry()
    hits: list[dict[str, Any]] = []
    for location, text in text_chunks(presentation):
        hits.extend(scan_text(location, text, myths))
    return hits


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Flag presentation myths with sourced replacements.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--presentation", help="presentation JSON from import_deck.py")
    group.add_argument("--text-file", help="plain text or Markdown file to scan")
    parser.add_argument("--out", help="write JSON here instead of stdout")
    args = parser.parse_args(argv)
    try:
        myths = load_registry()
        if args.presentation:
            hits = scan_presentation(pa.load_json(pa.local_file(args.presentation, pa.MAX_DECK_BYTES)), myths)
        else:
            path = pa.local_file(args.text_file, pa.MAX_TEXT_BYTES)
            hits = scan_text(path.name, path.read_text(encoding="utf-8", errors="replace"), myths)
    except pa.AdapterError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    pa.write_output(pa.dump_json({"schema": "presentation-brain.myth-scan.v1", "hits": hits}), args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
