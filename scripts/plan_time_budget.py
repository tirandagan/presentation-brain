#!/usr/bin/env python3
"""Time-budget and cut-plan calculator for a presentation.

Sources (see references/source-ledger.json):
- src-036e: plan stage delivery at 120-150 wpm (130 default); natural speech runs faster.
- src-030: section split of about 10-20% intro, 70-85% body, 5-10% close.
- src-037, src-033a: cut whole modules (core, support, optional) and move proof to the
  appendix; never speak faster.
- src-036a/b/c/d, src-034, src-081a, src-033a: format rules (3MT, PechaKucha, Ignite,
  lightning, TED, elevator).

Usage:
  python3 scripts/plan_time_budget.py --minutes 10 [--presentation presentation.json] \
      [--format ignite] [--qa-buffer 2] [--out plan.json]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
import presentation_adapter as pa  # noqa: E402

CUT_LEVELS = ((1.0, "100%"), (0.5, "50%"), (0.25, "25% (elevator)"))
TIER_ORDER = {"core": 0, "support": 1, "optional": 2}


def word_budget(minutes: float) -> dict[str, int]:
    return {
        "plan": round(minutes * pa.PLAN_WPM),
        "min": round(minutes * pa.WPM_RANGE[0]),
        "max": round(minutes * pa.WPM_RANGE[1]),
    }


def section_split(sections: list[dict[str, Any]], kind: str = "talk-track") -> dict[str, Any]:
    """Intro, body, and close shares. Sections tagged [intro] or [close] count toward those parts;
    otherwise the first section is the intro and the last is the close."""
    if kind == "speaker-notes":
        return {"status": "not-assessed",
                "reason": "speaker notes are per-slide cues, not the spoken script; time the split on a talk track"}
    total = sum(s["words"] for s in sections)
    if len(sections) < 3 or total == 0:
        return {"status": "not-assessed", "reason": "needs at least 3 talk-track sections (intro, body, close)"}
    intro = [s for s in sections if s.get("role") == "intro"] or [sections[0]]
    close = [s for s in sections if s.get("role") == "close"] or [sections[-1]]
    framed = {s["n"] for s in intro} | {s["n"] for s in close}
    if len(framed) >= len(sections):
        return {"status": "not-assessed", "reason": "every section is tagged intro or close, so there is no body to measure"}
    shares = {
        "intro": sum(s["words"] for s in intro) / total,
        "body": sum(s["words"] for s in sections if s["n"] not in framed) / total,
        "close": sum(s["words"] for s in close) / total,
    }
    parts = {}
    for name, share in shares.items():
        low, high = pa.SECTION_SPLIT[name]
        status = "ok" if low <= share <= high else ("under" if share < low else "over")
        parts[name] = {"share": round(share, 3), "target": [low, high], "status": status}
    return {"status": "assessed", "parts": parts, "sources": ["src-030"]}


def cut_plan(sections: list[dict[str, Any]], slot_minutes: float) -> list[dict[str, Any]]:
    """Keep the opening, the close, and core modules first; then add whole modules by tier."""
    if not sections:
        return []
    last = len(sections)
    plans = []
    for fraction, label in CUT_LEVELS:
        budget = round(fraction * slot_minutes * pa.PLAN_WPM)
        protected = [s for s in sections if s["n"] in (1, last) or s["tag"] == "core"]
        kept = {s["n"] for s in protected}
        used = sum(s["words"] for s in protected)
        rest = sorted((s for s in sections if s["n"] not in kept), key=lambda s: (TIER_ORDER.get(s["tag"], 1), s["n"]))
        for section in rest:
            if used + section["words"] <= budget:
                kept.add(section["n"])
                used += section["words"]
        kept_sections = [s for s in sections if s["n"] in kept]
        moved = [s for s in sections if s["n"] not in kept]
        note = ""
        if used > budget:
            note = (
                f"protected core exceeds this budget by {used - budget} words: tighten wording inside core modules "
                "or cut a core module deliberately; never speak faster"
            )
        plans.append({
            "level": label,
            "budget_words": budget,
            "kept": [{"n": s["n"], "title": s["title"], "tag": s["tag"], "words": s["words"]} for s in kept_sections],
            "move_to_appendix_or_qa": [{"n": s["n"], "title": s["title"], "tag": s["tag"], "words": s["words"]} for s in moved],
            "words": used,
            "estimated_minutes": round(used / pa.PLAN_WPM, 2),
            "fits": used <= budget,
            "note": note,
        })
    return plans


def format_check(fmt: str | None, slide_count: int | None, estimated_plan_minutes: float | None,
                 requested_slot: float | None = None) -> dict[str, Any] | None:
    if not fmt:
        return None
    rule = pa.FORMATS.get(fmt)
    if rule is None:
        raise pa.AdapterError(f"unknown format '{fmt}': use one of {', '.join(pa.FORMATS)}")
    issues = []
    slot_notes = []
    if requested_slot is not None and requested_slot > rule["max_minutes"]:
        slot_notes.append(
            f"{rule['label']} allows {rule['max_minutes']:g} minutes, but the time you gave leaves {requested_slot:g} minutes "
            f"for the talk; this plan uses {rule['max_minutes']:g}. Confirm the exact slot with the organizer"
        )
    if rule["slides_exact"] is not None and slide_count is not None and slide_count != rule["slides_exact"]:
        issues.append(f"{rule['label']} requires exactly {rule['slides_exact']} slide(s); deck has {slide_count}")
    if estimated_plan_minutes is not None and estimated_plan_minutes > rule["max_minutes"]:
        issues.append(
            f"{rule['label']} allows {rule['max_minutes']:.2f} minutes; talk track runs about {estimated_plan_minutes:.2f} minutes at {pa.PLAN_WPM} wpm"
        )
    return {"format": fmt, "label": rule["label"], "rule": rule["rule"], "issues": issues, "slot_notes": slot_notes,
            "sources": rule["sources"]}


def plan(minutes: float, presentation: dict[str, Any] | None = None, fmt: str | None = None,
         qa_buffer: float = 0.0) -> dict[str, Any]:
    if minutes <= 0:
        raise pa.AdapterError("time allotted must be greater than 0 minutes")
    if qa_buffer < 0 or qa_buffer >= minutes:
        raise pa.AdapterError("Q&A buffer must be at least 0 and smaller than the time allotted")
    requested_slot = round(minutes - qa_buffer, 2)
    slot = requested_slot
    if fmt and fmt in pa.FORMATS:
        slot = min(slot, pa.FORMATS[fmt]["max_minutes"])
    result: dict[str, Any] = {
        "schema": "presentation-brain.time-plan.v1",
        "time_allotted_minutes": minutes,
        "qa_buffer_minutes": qa_buffer,
        "talk_slot_minutes": slot,
        "wpm": {"plan": pa.PLAN_WPM, "range": list(pa.WPM_RANGE)},
        "word_budget": word_budget(slot),
        "section_targets": {name: list(bounds) for name, bounds in pa.SECTION_SPLIT.items()},
        "sources": ["src-036e", "src-030", "src-037", "src-033a"],
    }
    talk = (presentation or {}).get("talk_track", {})
    sections = talk.get("sections", [])
    kind = talk.get("source", {}).get("kind", "talk-track")
    slide_count = (presentation or {}).get("deck", {}).get("slide_count")
    if sections:
        words = sum(s["words"] for s in sections)
        minutes_est = pa.wpm_minutes(words)
        result["talk_track"] = {
            "words": words,
            "basis": kind,
            "estimated_minutes": minutes_est,
            "overrun_pct": round((minutes_est["plan"] - slot) / slot * 100, 1),
            "coverage": round(minutes_est["plan"] / slot, 2),
            "section_split": section_split(sections, kind),
        }
        result["cut_plan"] = cut_plan(sections, slot)
    else:
        result["talk_track"] = None
        result["cut_plan"] = []
    estimated = result["talk_track"]["estimated_minutes"]["plan"] if result["talk_track"] else None
    result["format_check"] = format_check(fmt, slide_count, estimated, requested_slot)
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Compute a time budget and cut plan for a talk.")
    parser.add_argument("--minutes", type=float, required=True, help="time allotted, in minutes")
    parser.add_argument("--presentation", help="presentation JSON from import_deck.py")
    parser.add_argument("--format", choices=sorted(pa.FORMATS), help="constrained talk format")
    parser.add_argument("--qa-buffer", type=float, default=0.0, help="minutes reserved for Q&A inside the slot")
    parser.add_argument("--out", help="write JSON here instead of stdout")
    args = parser.parse_args(argv)
    try:
        presentation = pa.load_json(pa.local_file(args.presentation, pa.MAX_DECK_BYTES)) if args.presentation else None
        result = plan(args.minutes, presentation, args.format, args.qa_buffer)
    except pa.AdapterError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    pa.write_output(pa.dump_json(result), args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
