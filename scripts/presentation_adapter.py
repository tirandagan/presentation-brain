#!/usr/bin/env python3
"""Shared helpers for the Presentation Brain domain adapter.

Zero-dependency (standard library only), offline, and deterministic. The adapter
never fetches URLs and never asks for credentials. Other adapter scripts import
this module from the same directory.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
LEDGER_PATH = REPO_ROOT / "references" / "source-ledger.json"
SCHEMA_DIR = REPO_ROOT / "references" / "schemas"
MYTH_REGISTRY_PATH = REPO_ROOT / "references" / "myth-registry.json"

# Speaking-rate planning (src-036e): plan stage delivery at 120-150 wpm, 130 wpm default.
PLAN_WPM = 130
WPM_RANGE = (120, 150)

# Section split (src-030): intro 10-20%, body 70-85%, close 5-10%.
SECTION_SPLIT = {"intro": (0.10, 0.20), "body": (0.70, 0.85), "close": (0.05, 0.10)}

FORUMS = ("keynote", "technical", "decision", "pre-read", "ceremonial", "constrained-format", "sales", "workshop", "panel")
GOALS = ("inform", "persuade", "inspire", "decide")
DELIVERY_MODES = ("in-room", "remote", "hybrid", "recorded")
# Notes-only timing below this share of the slot is too thin to call the talk on time (cues, not a script).
NOTES_COVERAGE_FLOOR = 0.5
SEVERITIES = ("P0", "P1", "P2", "P3")
MODULE_TAGS = ("core", "support", "optional")

# Constrained formats. Rules come from each format's official source.
FORMATS: dict[str, dict[str, Any]] = {
    "3mt": {"label": "Three Minute Thesis (3MT)", "max_minutes": 3.0, "slides_exact": 1, "advance_seconds": None,
            "rule": "3:00 maximum (disqualified if over); one static slide; no transitions, animation, media, or props",
            "sources": ["src-036a"]},
    "pechakucha": {"label": "PechaKucha 20x20", "max_minutes": 6 + 40 / 60, "slides_exact": 20, "advance_seconds": 20,
                   "rule": "20 slides auto-advancing every 20 seconds (6:40 total)", "sources": ["src-036b"]},
    "ignite": {"label": "Ignite", "max_minutes": 5.0, "slides_exact": 20, "advance_seconds": 15,
               "rule": "20 slides auto-advancing every 15 seconds (5:00 total)", "sources": ["src-036c"]},
    "lightning": {"label": "Lightning talk", "max_minutes": 5.0, "slides_exact": None, "advance_seconds": None,
                  "rule": "5:00 hard cap with a warning and a cutoff", "sources": ["src-036d"]},
    "ted": {"label": "TED / TEDx", "max_minutes": 18.0, "slides_exact": None, "advance_seconds": None,
            "rule": "up to 18 minutes, one clear idea", "sources": ["src-034", "src-081a"]},
    "elevator": {"label": "Elevator test", "max_minutes": 0.5, "slides_exact": 0, "advance_seconds": None,
                 "rule": "30 seconds: the big idea plus the audience benefit", "sources": ["src-033a"]},
}

MAX_DECK_BYTES = 50 * 1024 * 1024
MAX_TEXT_BYTES = 2 * 1024 * 1024

WORD_RE = re.compile(r"[A-Za-z0-9À-ɏ]+(?:['’.\-][A-Za-z0-9À-ɏ]+)*")


class AdapterError(Exception):
    """Raised for malformed or unsupported input. CLIs exit with status 2."""


def word_count(text: str) -> int:
    return len(WORD_RE.findall(text or ""))


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def refuse_remote(value: str) -> None:
    if re.match(r"^[a-z][a-z0-9+.\-]*://", value.strip(), re.I):
        raise AdapterError(
            "remote inputs are not fetched: export the deck or talk track to a local file "
            "(the adapter is offline and never asks for credentials)"
        )


def local_file(value: str, max_bytes: int) -> Path:
    refuse_remote(value)
    path = Path(value).expanduser()
    if not path.is_file():
        raise AdapterError(f"input file not found: {path.name}")
    size = path.stat().st_size
    if size == 0:
        raise AdapterError(f"input file is empty: {path.name}")
    if size > max_bytes:
        raise AdapterError(f"input file too large ({size} bytes > {max_bytes}): {path.name}")
    return path


def load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise AdapterError(f"invalid JSON in {path.name}: {exc}") from exc


def dump_json(data: Any) -> str:
    return json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def write_output(text: str, out: str | None) -> None:
    if out:
        Path(out).expanduser().write_text(text, encoding="utf-8")
    else:
        print(text, end="")


def load_ledger(path: Path | None = None) -> dict[str, dict[str, Any]]:
    data = load_json(path or LEDGER_PATH)
    return {str(s.get("id")): s for s in data.get("sources", []) if isinstance(s, dict) and s.get("id")}


def load_schema(name: str) -> dict[str, Any]:
    return load_json(SCHEMA_DIR / name)


def check_schema(obj: Any, schema: dict[str, Any], where: str = "$") -> list[str]:
    """Minimal JSON-Schema subset validator: type, required, properties, items, enum, minimum."""
    errors: list[str] = []
    expected = schema.get("type")
    types = expected if isinstance(expected, list) else [expected] if expected else []
    py_types = {"object": dict, "array": list, "string": str, "integer": int, "number": (int, float), "boolean": bool, "null": type(None)}
    if types and not any(
        isinstance(obj, py_types[t]) and not (t in {"integer", "number"} and isinstance(obj, bool)) for t in types
    ):
        return [f"{where}: expected {'/'.join(types)}"]
    if "enum" in schema and obj not in schema["enum"]:
        errors.append(f"{where}: {obj!r} not in {schema['enum']}")
    if "minimum" in schema and isinstance(obj, (int, float)) and not isinstance(obj, bool) and obj < schema["minimum"]:
        errors.append(f"{where}: {obj} < minimum {schema['minimum']}")
    if isinstance(obj, dict):
        for key in schema.get("required", []):
            if key not in obj:
                errors.append(f"{where}: missing required key '{key}'")
        for key, sub in schema.get("properties", {}).items():
            if key in obj:
                errors.extend(check_schema(obj[key], sub, f"{where}.{key}"))
    if isinstance(obj, list) and isinstance(schema.get("items"), dict):
        for index, item in enumerate(obj):
            errors.extend(check_schema(item, schema["items"], f"{where}[{index}]"))
    return errors


def load_brief(path_value: str) -> dict[str, Any]:
    path = local_file(path_value, MAX_TEXT_BYTES)
    brief = load_json(path)
    errors = check_schema(brief, load_schema("presentation-brief.schema.json"))
    if errors:
        raise AdapterError("invalid brief: " + "; ".join(errors))
    return brief


def wpm_minutes(words: int) -> dict[str, float]:
    return {
        "plan": round(words / PLAN_WPM, 2),
        "fast": round(words / WPM_RANGE[1], 2),
        "slow": round(words / WPM_RANGE[0], 2),
    }
