#!/usr/bin/env python3
"""Score a presentation against the Presentation Critique Flow.

Mechanical checks become numbered findings (F1..Fn) with P0-P3 severity, a
location, a fix, and ledger sources: time fit, section split, format rules,
slide density by forum, chunking, headline style, alt text, closing slide, and
myths. Story dimensions and Nielsen heuristic scores need human or agent
judgment, so they are emitted as rubric items with collected evidence and a null
score rather than invented numbers.

Usage:
  python3 scripts/score_critique.py --presentation presentation.json --brief brief.json [--out critique.json]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plan_time_budget  # noqa: E402
import presentation_adapter as pa  # noqa: E402
import scan_myths  # noqa: E402

# On-screen words per slide above which a slide is flagged as dense for the forum.
# These thresholds are this brain's configurable heuristic, not research constants;
# the underlying finding is that text-dense slides suppress speech (src-015b).
DENSITY_THRESHOLDS: dict[str, int | None] = {
    "keynote": 25,
    "technical": 40,
    "decision": 75,
    "pre-read": None,
    "ceremonial": 15,
    "constrained-format": 25,
}
DENSITY_FIX = {
    "keynote": "Keep one idea and a visual anchor on screen; move the words into the talk track (src-011).",
    "technical": "Use a sentence headline plus visual evidence instead of text blocks (src-014a, src-014b).",
    "decision": "Keep the action title and the evidence; move supporting detail to the appendix (src-012, src-033a).",
    "ceremonial": "Let the story carry it; drop on-screen text or the slide entirely.",
    "constrained-format": "Auto-advancing formats reward images; cut the text to a few words (src-036b, src-036c).",
}
FILENAME_ALT_RE = re.compile(r"^[\w\-. ]+\.(png|jpe?g|gif|bmp|svg|webp|tiff?|emf|wmf|heic)$", re.I)
CLOSING_RE = re.compile(r"^\s*(thank\s*you|thanks|questions\??|any questions\??|q\s*&\s*a)\s*[.!?]*\s*$", re.I)
CHECK_ORDER = ["time-fit", "format", "section-split", "myth", "density", "chunking", "headline", "slide-title",
               "alt-text", "closing"]

STORY_DIMENSIONS = [
    {"name": "Big idea", "question": "Can the talk be stated in one sentence, as one clear idea offered to the audience?", "sources": ["src-034", "src-001"]},
    {"name": "Structure", "question": "Does the structure fit the forum: answer-first SCQ for decisions, a contrast arc for keynotes?", "sources": ["src-009", "src-001"]},
    {"name": "Opening", "question": "Does it open with an empowerment promise rather than a cold joke?", "sources": ["src-035"]},
    {"name": "Close", "question": "Does it end on the core contribution, not 'Thank you' or 'Questions?'?", "sources": ["src-035"]},
    {"name": "Talk-track flow", "question": "Is the talk track written for the ear, with signposts and verbal punctuation?", "sources": ["src-035"]},
]
HEURISTICS = [
    (1, "Visibility of system status", "The audience always knows where they are: signposts and section markers"),
    (2, "Match between system and the real world", "The audience's vocabulary and conventions, not internal jargon"),
    (3, "User control and freedom", "Read-ahead decks are navigable; live, whole modules can be skipped"),
    (4, "Consistency and standards", "One meaning per color, stable type roles, consistent chart encoding"),
    (5, "Error prevention", "Graphical integrity: honest baselines and proportional encodings"),
    (6, "Recognition rather than recall", "Direct labels and persistent cues; no legend matching"),
    (7, "Flexibility and efficiency of use", "Layered depth: core slides plus an appendix for experts"),
    (8, "Aesthetic and minimalist design", "Every extra unit of information competes with the signal"),
    (9, "Help users recognize, diagnose, and recover from errors", "Name the obvious objection before Q&A"),
    (10, "Help and documentation", "A leave-behind or handout for detail"),
]
PERSONAS = [
    {"name": "Skeptical exec", "check": "Answer first, evidence, and an explicit ask; no buried decision.", "sources": ["src-009", "src-033b"]},
    {"name": "Newcomer", "check": "Vocabulary and context defined; why it matters stated early.", "sources": ["src-024"]},
    {"name": "Accessibility needs", "check": "Text contrast of at least 4.5:1, color never the only code, visuals described aloud, alt text present.", "sources": ["src-029a", "src-029b", "src-056"]},
    {"name": "Remote viewer", "check": "Readable on a small screen; no pointer-dependent references; dense charts simplified.", "sources": ["src-029a"]},
]


def _finding(severity: str, check: str, location: str, problem: str, fix: str, sources: list[str], slide: int = 0) -> dict[str, Any]:
    return {"severity": severity, "check": check, "location": location, "problem": problem, "fix": fix,
            "sources": sources, "_slide": slide}


def score(presentation: dict[str, Any], brief: dict[str, Any], ledger: dict[str, dict[str, Any]] | None = None) -> dict[str, Any]:
    ledger = ledger if ledger is not None else pa.load_ledger()
    forum = brief["forum"]
    slides = presentation["deck"]["slides"]
    talk = presentation["talk_track"]
    findings: list[dict[str, Any]] = []

    # Time fit, section split, and format rules.
    time = plan_time_budget.plan(float(brief["time_minutes"]), presentation, brief.get("format"),
                                 float(brief.get("qa_buffer_minutes", 0)))
    slot = time["talk_slot_minutes"]
    if time["talk_track"] is None:
        findings.append(_finding("P1", "time-fit", "talk track", "No talk track or speaker notes, so the talk cannot be timed.",
                                 "Add speaker notes or a talk track, then re-run the time budget.", ["src-030", "src-036e"]))
    else:
        est = time["talk_track"]["estimated_minutes"]
        pct = time["talk_track"]["overrun_pct"]
        if pct > 0:
            half = next((p for p in time["cut_plan"] if p["level"] == "50%"), None)
            full = time["cut_plan"][0]
            drop = ", ".join(m["title"] for m in full["move_to_appendix_or_qa"]) or "none needed at full length"
            findings.append(_finding(
                "P0" if pct > 10 else "P1", "time-fit", "talk track (whole)",
                f"Runs about {est['plan']:.1f} min at {pa.PLAN_WPM} wpm (range {est['fast']:.1f}-{est['slow']:.1f}) against a "
                f"{slot:g}-minute talk slot ({pct:+.1f}%).",
                f"Cut whole modules, never speak faster. To fit the slot, move: {drop}."
                + (f" The 50% plan keeps {len(half['kept'])} module(s)." if half else ""),
                ["src-036e", "src-037", "src-033a"]))
        split = time["talk_track"]["section_split"]
        if split["status"] == "assessed":
            parts = split["parts"]
            if parts["close"]["status"] == "under":
                findings.append(_finding("P1", "section-split", "closing section",
                                         f"The close is {parts['close']['share'] * 100:.1f}% of the talk; the target is 5-10%.",
                                         "Protect the close: end on the core contribution and the ask.", ["src-030", "src-035"]))
            if parts["intro"]["status"] == "over":
                findings.append(_finding("P2", "section-split", "opening section",
                                         f"The introduction is {parts['intro']['share'] * 100:.1f}% of the talk; the target is 10-20%.",
                                         "Get to the first substantive point sooner; open with the empowerment promise.", ["src-030", "src-035"]))
            for name in ("body",):
                if parts[name]["status"] != "ok":
                    findings.append(_finding("P3", "section-split", f"{name} sections",
                                             f"The body is {parts[name]['share'] * 100:.1f}% of the talk; the target is 70-85%.",
                                             "Rebalance time toward the main argument.", ["src-030"]))
    if time["format_check"]:
        for issue in time["format_check"]["issues"]:
            findings.append(_finding("P0", "format", time["format_check"]["label"], issue,
                                     f"Follow the format rule: {time['format_check']['rule']}.", time["format_check"]["sources"]))

    # Myths.
    myth_hits = scan_myths.scan_presentation(presentation)
    for hit in myth_hits:
        findings.append(_finding("P1" if hit["tag"] == "folklore" else "P2", "myth", hit["location"],
                                 f"Myth ({hit['tag']}): {hit['myth']}. Found: \"{hit['excerpt']}\"",
                                 f"{hit['replacement']} Evidence: {hit['evidence']}", hit["sources"],
                                 _slide_number(hit["location"])))

    # Slide-level checks.
    threshold = DENSITY_THRESHOLDS[forum]
    dense, chunked, missing_alt, charts = [], [], 0, []
    titles_seen: dict[str, int] = {}
    for slide in slides:
        n = slide["n"]
        loc = f"slide {n}" + (f" ({slide['title']})" if slide["title"] else "")
        if threshold is not None and slide["words_on_screen"] > threshold:
            dense.append(n)
            findings.append(_finding("P1" if slide["words_on_screen"] > 2 * threshold else "P2", "density", loc,
                                     f"{slide['words_on_screen']} words on screen; above the {threshold}-word guide for a {forum} forum. "
                                     "Text-dense slides pull attention from the speaker.",
                                     DENSITY_FIX[forum], ["src-015b", "src-012"], n))
        if slide["max_bullet_group"] > 4:
            chunked.append(n)
            findings.append(_finding("P1" if slide["max_bullet_group"] > 7 else "P2", "chunking", loc,
                                     f"A group of {slide['max_bullet_group']} bullets; working memory handles about 4 items per group.",
                                     "Chunk into groups of 4 or fewer, or reveal the points one at a time with builds.",
                                     ["src-072b", "src-068b", "src-016"], n))
        if not slide["title"]:
            if n > 1:
                findings.append(_finding("P3", "slide-title", loc, "Slide has no title.",
                                         "Give every slide a unique title so screen readers and navigation work.", ["src-056"], n))
        else:
            key = slide["title"].strip().lower()
            if key in titles_seen and not CLOSING_RE.match(slide["title"]):
                findings.append(_finding("P3", "slide-title", loc, f"Title duplicates slide {titles_seen[key]}.",
                                         "Make slide titles unique.", ["src-056"], n))
            titles_seen.setdefault(key, n)
            if forum in {"technical", "decision"} and 1 < n < len(slides) and pa.word_count(slide["title"]) < 5:
                sources = ["src-014a", "src-014b"] if forum == "technical" else ["src-012", "src-009"]
                findings.append(_finding("P2", "headline", loc,
                                         f"Topic-phrase title (\"{slide['title']}\"); this forum needs the point stated as a sentence.",
                                         "Rewrite the title as the slide's takeaway: an assertion (technical) or action title (decision).",
                                         sources, n))
        blank_alt = sum(1 for image in slide["images"] if not image["alt"] or FILENAME_ALT_RE.match(image["alt"]))
        if blank_alt:
            missing_alt += blank_alt
            findings.append(_finding("P2", "alt-text", loc, f"{blank_alt} image(s) without meaningful alt text (missing, or only a file name).",
                                     "Add meaningful alt text and describe essential visuals aloud.", ["src-056", "src-029a"], n))
        if slide["charts"]:
            charts.append(n)
    if slides and CLOSING_RE.match(slides[-1]["title"] or ""):
        last = slides[-1]
        findings.append(_finding("P2", "closing", f"slide {last['n']} ({last['title']})",
                                 "The talk ends on a 'Thank you' or 'Questions?' slide.",
                                 "End on your core contribution or the ask; take questions with that slide still showing.",
                                 ["src-035"], last["n"]))

    findings.sort(key=lambda f: (pa.SEVERITIES.index(f["severity"]), CHECK_ORDER.index(f["check"]), f["_slide"], f["location"]))
    for index, finding in enumerate(findings, start=1):
        finding.pop("_slide")
        finding["id"] = f"F{index}"
    summary = {sev: sum(1 for f in findings if f["severity"] == sev) for sev in pa.SEVERITIES}
    verdict = "blocked" if summary["P0"] else "needs-work" if summary["P1"] else "ready-for-judgment-review"

    heuristics = []
    evidence_by_h: dict[int, list[str]] = {
        1: [f"{len(talk['sections'])} talk-track section(s)"],
        5: [f"{len(charts)} slide(s) with charts need a graphical-integrity check"] if charts else [],
        6: [f"charts on slide(s) {', '.join(map(str, charts))}: check for direct labels"] if charts else [],
        8: [f"{len(dense)} slide(s) above the density guide"] if threshold is not None else ["no density guide for pre-read forums"],
        10: ["a leave-behind or appendix is expected for this forum"] if forum in {"decision", "pre-read", "technical"} else [],
    }
    for number, name, translation in HEURISTICS:
        heuristics.append({"n": number, "name": name, "slide_translation": translation, "score": None,
                           "status": "judgment-required", "evidence": evidence_by_h.get(number, [])})
    manual_checks = [
        {"location": f"slide {n}", "check": "Run the graphical-integrity and perception check (honest baseline, proportional encoding, direct labels).",
         "sources": ["src-017", "src-019a"]}
        for n in charts
    ]
    personas = [dict(p) for p in PERSONAS]
    personas[2]["auto_flags"] = [f"{missing_alt} image(s) without alt text"] if missing_alt else []
    personas[3]["auto_flags"] = [f"dense slide(s): {', '.join(map(str, dense))}"] if dense else []

    critique = {
        "schema": "presentation-brain.critique.v1",
        "generated_by": "scripts/score_critique.py",
        "brief": brief,
        "presentation_source": presentation["deck"]["source"],
        "verdict": verdict,
        "summary": summary,
        "time": time,
        "density": {"forum": forum, "threshold_words_per_slide": threshold,
                    "threshold_basis": "configurable brain heuristic; the finding it applies is that text-dense slides suppress speech (src-015b)",
                    "dense_slides": dense},
        "cognitive_load": {"measured": {"chunking (no more than 4 items per group)": chunked},
                           "band": "not-assessed",
                           "note": "Only the chunking item is machine-measured; score the other checklist items in judgment review (src-072b)."},
        "myths": myth_hits,
        "story": {"status": "judgment-required", "max_score": 20,
                  "dimensions": [dict(d, score=None) for d in STORY_DIMENSIONS]},
        "heuristics": heuristics,
        "personas": personas,
        "manual_checks": manual_checks,
        "findings": findings,
    }
    cited = set()
    for item in [*findings, *myth_hits, *STORY_DIMENSIONS, *PERSONAS, *manual_checks]:
        cited.update(item.get("sources", []))
    cited.update(time["sources"])
    cited.update(["src-015b", "src-072b", "src-024", "src-072a"])
    unknown = sorted(s for s in cited if s not in ledger)
    if unknown:
        raise pa.AdapterError(f"critique cites sources missing from the ledger: {', '.join(unknown)}")
    critique["sources_cited"] = sorted(cited)
    errors = pa.check_schema(critique, pa.load_schema("critique.schema.json"))
    if errors:
        raise pa.AdapterError("critique failed its schema: " + "; ".join(errors[:5]))
    return critique


def _slide_number(location: str) -> int:
    match = re.match(r"slide (\d+)", location)
    return int(match.group(1)) if match else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Score a presentation against the Presentation Critique Flow.")
    parser.add_argument("--presentation", required=True, help="presentation JSON from import_deck.py")
    parser.add_argument("--brief", required=True, help="presentation brief JSON (audience, forum, time)")
    parser.add_argument("--out", help="write JSON here instead of stdout")
    args = parser.parse_args(argv)
    try:
        presentation = pa.load_json(pa.local_file(args.presentation, pa.MAX_DECK_BYTES))
        errors = pa.check_schema(presentation, pa.load_schema("presentation.schema.json"))
        if errors:
            raise pa.AdapterError("invalid presentation JSON: " + "; ".join(errors[:5]))
        critique = score(presentation, pa.load_brief(args.brief))
    except pa.AdapterError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    pa.write_output(pa.dump_json(critique), args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
