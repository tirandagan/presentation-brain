#!/usr/bin/env python3
"""Render a critique JSON (from score_critique.py) as a Markdown report.

Follows the report order in the Presentation Critique Flow: verdict, scores,
fit check, priority findings, minor notes, judgment review, cut plan, manual
checks, and sources. Every cited source is resolved from
references/source-ledger.json to its title and URL; unknown ids are an error.

Usage:
  python3 scripts/render_critique_report.py --critique critique.json [--out report.md]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
import presentation_adapter as pa  # noqa: E402

VERDICT_TEXT = {
    "blocked": "Blocked: at least one P0 finding must be fixed before this talk is ready.",
    "needs-work": "Needs work: no blocking issues, but P1 findings weaken the talk.",
    "ready-for-judgment-review": "No mechanical blockers. Finish the judgment review (story and heuristics) below.",
}


def _cell(text: Any) -> str:
    return " ".join(str(text).split()).replace("|", "/")


def _src(ids: list[str]) -> str:
    return ", ".join(ids)


def _findings_table(findings: list[dict[str, Any]]) -> str:
    if not findings:
        return "None.\n"
    rows = ["| ID | Severity | Location | Problem | Fix | Sources |", "|---|---|---|---|---|---|"]
    for f in findings:
        rows.append(f"| {f['id']} | {f['severity']} | {_cell(f['location'])} | {_cell(f['problem'])} | {_cell(f['fix'])} | {_src(f['sources'])} |")
    return "\n".join(rows) + "\n"


def render(critique: dict[str, Any], ledger: dict[str, dict[str, Any]] | None = None) -> str:
    ledger = ledger if ledger is not None else pa.load_ledger()
    unknown = [s for s in critique["sources_cited"] if s not in ledger]
    if unknown:
        raise pa.AdapterError(f"critique cites sources missing from the ledger: {', '.join(unknown)}")
    brief = critique["brief"]
    time = critique["time"]
    summary = critique["summary"]
    priority = [f for f in critique["findings"] if f["severity"] in ("P0", "P1")]
    minor = [f for f in critique["findings"] if f["severity"] in ("P2", "P3")]
    out: list[str] = []
    add = out.append

    add(f"# Presentation Critique: {brief['title']}\n")
    add(f"**Verdict:** {VERDICT_TEXT[critique['verdict']]}\n")
    add(f"Audience: {brief['audience']}. Forum: {brief['forum']}. Goal: {brief['goal']}. "
        f"Time allotted: {brief['time_minutes']:g} min (Q&A buffer {brief.get('qa_buffer_minutes', 0):g} min). "
        f"Deck: `{critique['presentation_source']['name']}`.\n")
    add("This report is advisory. Mechanical checks are computed; story and heuristic scores need a reviewer's judgment.\n")

    add("## Scores\n")
    add("| Measure | Result |\n|---|---|")
    add(f"| Findings | P0: {summary['P0']}, P1: {summary['P1']}, P2: {summary['P2']}, P3: {summary['P3']} |")
    add(f"| Story (out of {critique['story']['max_score']}) | judgment required |")
    add("| Slide heuristics (out of 40) | judgment required; evidence collected below |")
    add(f"| Myths flagged | {len(critique['myths'])} |")
    chunked = next(iter(critique["cognitive_load"]["measured"].values()))
    add(f"| Chunking (no more than 4 items per group) | {'slides ' + ', '.join(map(str, chunked)) if chunked else 'no failures'} |\n")

    add("## Fit check\n")
    add(f"Talk slot: {time['talk_slot_minutes']:g} min. Word budget at {time['wpm']['plan']} wpm: "
        f"{time['word_budget']['plan']} words (range {time['word_budget']['min']}-{time['word_budget']['max']}).\n")
    talk = time["talk_track"]
    if talk:
        est = talk["estimated_minutes"]
        add(f"Talk track: {talk['words']} words, about {est['plan']:g} min (range {est['fast']:g}-{est['slow']:g}), "
            f"{talk['overrun_pct']:+g}% against the slot.\n")
        split = talk["section_split"]
        if split["status"] == "assessed":
            add("| Part | Share | Target | Status |\n|---|---|---|---|")
            for name, part in split["parts"].items():
                add(f"| {name} | {part['share'] * 100:.1f}% | {part['target'][0]:.0%}-{part['target'][1]:.0%} | {part['status']} |")
            add("")
        else:
            add(f"Section split not assessed: {split['reason']}.\n")
    else:
        add("No talk track or speaker notes, so the talk could not be timed.\n")
    density = critique["density"]
    guide = density["threshold_words_per_slide"]
    add(f"Slide density for a {density['forum']} forum: "
        + (f"guide of {guide} on-screen words per slide; dense slides: {', '.join(map(str, density['dense_slides'])) or 'none'}."
           if guide is not None else "no density guide (pre-read material is meant to be read).")
        + f" Basis: {density['threshold_basis']}.\n")
    if time.get("format_check"):
        fc = time["format_check"]
        add(f"Format: {fc['label']} ({fc['rule']}). " + ("Issues: " + "; ".join(fc["issues"]) if fc["issues"] else "No format issues.") + "\n")

    add("## Priority findings (P0-P1)\n")
    add(_findings_table(priority))
    add("## Minor notes (P2-P3)\n")
    add(_findings_table(minor))

    add("## Judgment review\n")
    add("Score each story dimension 0-4 before the slides (see [[Presentation Critique Flow (intake to story scoring to slide heuristics to prior|Presentation Critique Flow]]).\n")
    add("| Story dimension | Question | Score | Sources |\n|---|---|---|---|")
    for d in critique["story"]["dimensions"]:
        add(f"| {d['name']} | {_cell(d['question'])} | ___ / 4 | {_src(d['sources'])} |")
    add("")
    add("Score each heuristic 0-4 or n/a (see [[Usability Heuristics for Slides]]).\n")
    add("| # | Heuristic | Slide translation | Evidence collected | Score |\n|---|---|---|---|---|")
    for h in critique["heuristics"]:
        add(f"| {h['n']} | {h['name']} | {_cell(h['slide_translation'])} | {_cell('; '.join(h['evidence'])) or '-'} | ___ |")
    add("")
    add("| Persona | What to check | Automatic flags | Sources |\n|---|---|---|---|")
    for p in critique["personas"]:
        add(f"| {p['name']} | {_cell(p['check'])} | {_cell('; '.join(p.get('auto_flags', []))) or '-'} | {_src(p['sources'])} |")
    add("")

    add("## Cut plan\n")
    if time["cut_plan"]:
        add("Cut whole modules, never speak faster (see [[Cutting a Talk When Time Is Slashed]]).\n")
        add("| Version | Budget (words) | Keep | Move to appendix or Q&A | Est. minutes | Fits |\n|---|---|---|---|---|---|")
        for p in time["cut_plan"]:
            keep = "; ".join(f"{m['title']} [{m['tag']}]" for m in p["kept"])
            moved = "; ".join(f"{m['title']} [{m['tag']}]" for m in p["move_to_appendix_or_qa"]) or "-"
            add(f"| {p['level']} | {p['budget_words']} | {_cell(keep)} | {_cell(moved)} | {p['estimated_minutes']:g} | {'yes' if p['fits'] else 'no'} |")
        add("")
        for p in time["cut_plan"]:
            if p["note"]:
                add(f"- {p['level']}: {p['note']}.")
        add("")
    else:
        add("No talk track sections, so no cut plan.\n")

    add("## Manual checks\n")
    if critique["manual_checks"]:
        for m in critique["manual_checks"]:
            add(f"- {m['location']}: {m['check']} ({_src(m['sources'])})")
        add("")
    else:
        add("None.\n")

    add("## Sources\n")
    for sid in critique["sources_cited"]:
        s = ledger[sid]
        add(f"- {sid}: {_cell(s['title'])} [{s['confidence']}]. {s['url']}")
    add("")
    add("Related: [[Presentation Myths and Folklore]], [[Time Budgets, Speaking Rate, and Constrained Formats]], "
        "[[Ballroom, Conference Room, and Handout Slide Density by Forum]].\n")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Render a critique JSON as a Markdown report with sources.")
    parser.add_argument("--critique", required=True, help="critique JSON from score_critique.py")
    parser.add_argument("--out", help="write Markdown here instead of stdout")
    args = parser.parse_args(argv)
    try:
        critique = pa.load_json(pa.local_file(args.critique, pa.MAX_DECK_BYTES))
        errors = pa.check_schema(critique, pa.load_schema("critique.schema.json"))
        if errors:
            raise pa.AdapterError("invalid critique JSON: " + "; ".join(errors[:5]))
        report = render(critique)
    except pa.AdapterError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    pa.write_output(report, args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
