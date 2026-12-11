#!/usr/bin/env python3
"""Render a critique JSON (from score_critique.py) as a Markdown report.

Follows the report order in the Presentation Critique Flow: verdict, scores,
fit check, strengths, priority findings, persona red flags, minor notes, story
and readiness review, slide heuristics, cut plan, manual checks, and sources.
Every cited source is resolved from references/source-ledger.json to its title
and URL; unknown ids are an error. The report is plain Markdown meant to be read
outside Obsidian, so it carries no wikilinks.

Judgment scores come from an optional judgment JSON written by the reviewer
before reading the mechanical findings:

  {"story": {"Big idea": {"score": 3, "note": "..."}},
   "readiness": {"Rehearsal": 2},
   "heuristics": {"1": 3, "7": "n/a"},
   "strengths": ["...", "..."],
   "summary": "One sentence on the overall verdict."}

Scores are integers 0-4. Only heuristics 7 and 10 may be "n/a".

Usage:
  python3 scripts/render_critique_report.py --critique critique.json [--judgment judgment.json] [--out report.md]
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


NA_HEURISTICS = {7, 10}
MAX_PRIORITY_SUMMARY = 5


def _score_value(value: Any, where: str, allow_na: bool = False) -> tuple[int | str, str]:
    note = ""
    if isinstance(value, dict):
        note = str(value.get("note", ""))
        value = value.get("score")
    if allow_na and value == "n/a":
        return "n/a", note
    if not isinstance(value, int) or isinstance(value, bool) or not 0 <= value <= 4:
        raise pa.AdapterError(f"judgment {where}: score must be an integer 0-4" + (" or 'n/a'" if allow_na else ""))
    return value, note


def validate_judgment(judgment: dict[str, Any], critique: dict[str, Any]) -> dict[str, Any]:
    """Check names and score ranges; return {story, readiness, heuristics, strengths, summary} normalized."""
    if not isinstance(judgment, dict):
        raise pa.AdapterError("judgment must be a JSON object")
    out: dict[str, Any] = {"story": {}, "readiness": {}, "heuristics": {}}
    for group in ("story", "readiness"):
        names = {d["name"] for d in critique.get(group, {}).get("dimensions", [])}
        for name, value in (judgment.get(group) or {}).items():
            if name not in names:
                raise pa.AdapterError(f"judgment {group}: unknown dimension '{name}'; expected one of {', '.join(sorted(names))}")
            out[group][name] = _score_value(value, f"{group}.{name}")
    numbers = {h["n"] for h in critique["heuristics"]}
    for key, value in (judgment.get("heuristics") or {}).items():
        try:
            n = int(key)
        except ValueError as exc:
            raise pa.AdapterError(f"judgment heuristics: '{key}' is not a heuristic number") from exc
        if n not in numbers:
            raise pa.AdapterError(f"judgment heuristics: no heuristic {n}")
        out["heuristics"][n] = _score_value(value, f"heuristics.{n}", allow_na=n in NA_HEURISTICS)
    strengths = judgment.get("strengths") or []
    if not isinstance(strengths, list) or not all(isinstance(x, str) and x.strip() for x in strengths):
        raise pa.AdapterError("judgment strengths must be a list of non-empty strings")
    out["strengths"] = [x.strip() for x in strengths]
    out["summary"] = str(judgment.get("summary", "")).strip()
    return out


def _total(scores: dict[Any, tuple[int | str, str]], count: int) -> str:
    numeric = [v for v, _ in scores.values() if v != "n/a"]
    na = sum(1 for v, _ in scores.values() if v == "n/a")
    if not scores:
        return "not scored yet"
    maximum = 4 * (count - na)
    text = f"{sum(numeric)} / {maximum}"
    if len(scores) < count:
        text += f" ({len(scores)} of {count} scored)"
    return text


def _findings_table(findings: list[dict[str, Any]]) -> str:
    if not findings:
        return "None.\n"
    rows = ["| ID | Severity | Location | Problem | Fix | Sources |", "|---|---|---|---|---|---|"]
    for f in findings:
        rows.append(f"| {f['id']} | {f['severity']} | {_cell(f['location'])} | {_cell(f['problem'])} | {_cell(f['fix'])} | {_src(f['sources'])} |")
    return "\n".join(rows) + "\n"


def render(critique: dict[str, Any], ledger: dict[str, dict[str, Any]] | None = None,
           judgment: dict[str, Any] | None = None) -> str:
    ledger = ledger if ledger is not None else pa.load_ledger()
    unknown = [s for s in critique["sources_cited"] if s not in ledger]
    if unknown:
        raise pa.AdapterError(f"critique cites sources missing from the ledger: {', '.join(unknown)}")
    j = validate_judgment(judgment, critique) if judgment is not None else {"story": {}, "readiness": {}, "heuristics": {}, "strengths": [], "summary": ""}
    brief = critique["brief"]
    time = critique["time"]
    summary = critique["summary"]
    readiness = critique.get("readiness", {"dimensions": [], "max_score": 0})
    priority = [f for f in critique["findings"] if f["severity"] in ("P0", "P1")]
    minor = [f for f in critique["findings"] if f["severity"] in ("P2", "P3")]
    out: list[str] = []
    add = out.append

    add(f"# Presentation Critique: {brief['title']}\n")
    add(f"**Verdict:** {VERDICT_TEXT[critique['verdict']]}" + (f" {j['summary']}" if j["summary"] else "") + "\n")
    meta = [f"Audience: {brief['audience']}.", f"Forum: {brief['forum']}."]
    if brief.get("delivery_mode"):
        meta.append(f"Delivery: {brief['delivery_mode']}.")
    meta.append(f"Goal: {brief['goal']}.")
    if brief.get("ask"):
        meta.append(f"Ask: {brief['ask']}.")
    meta.append(f"Time allotted: {brief['time_minutes']:g} min (Q&A buffer {brief.get('qa_buffer_minutes', 0):g} min).")
    if brief.get("speaker_style"):
        meta.append(f"Speaker style: {brief['speaker_style']}.")
    meta.append(f"Deck: `{critique['presentation_source']['name']}`.")
    add(" ".join(meta) + "\n")
    add("This report is advisory. Mechanical checks are computed; story, readiness, and heuristic scores come from the reviewer's judgment.\n")

    add("## Scores\n")
    add("| Measure | Result |\n|---|---|")
    add(f"| Findings | P0: {summary['P0']}, P1: {summary['P1']}, P2: {summary['P2']}, P3: {summary['P3']} |")
    add(f"| Story | {_total(j['story'], len(critique['story']['dimensions']))} |")
    add(f"| Readiness | {_total(j['readiness'], len(readiness['dimensions']))} |")
    add(f"| Slide heuristics | {_total(j['heuristics'], len(critique['heuristics']))} |")
    add(f"| Myths flagged | {len(critique['myths'])} |")
    chunked = next(iter(critique["cognitive_load"]["measured"].values()))
    add(f"| Chunking (no more than 4 items per group) | {'slides ' + ', '.join(map(str, chunked)) if chunked else 'no failures'} |\n")

    add("## Fit check\n")
    add(f"Talk slot: {time['talk_slot_minutes']:g} min. Word budget at {time['wpm']['plan']} wpm: "
        f"{time['word_budget']['plan']} words (range {time['word_budget']['min']}-{time['word_budget']['max']}).\n")
    talk = time["talk_track"]
    if talk:
        est = talk["estimated_minutes"]
        label = "Speaker notes (no talk track supplied)" if talk.get("basis") == "speaker-notes" else "Talk track"
        add(f"{label}: {talk['words']} words, about {est['plan']:g} min (range {est['fast']:g}-{est['slow']:g}), "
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
        problems = [*fc["issues"], *fc.get("slot_notes", [])]
        add(f"Format: {fc['label']} ({fc['rule']}). " + ("Issues: " + "; ".join(problems) if problems else "No format issues.") + "\n")

    add("## Strengths\n")
    if j["strengths"]:
        for item in j["strengths"]:
            add(f"- {item}")
        add("")
    else:
        add("Not reviewed yet: strengths come from the judgment review.\n")

    add("## Priority findings (P0-P1)\n")
    if priority:
        add("Fix first: " + ", ".join(f["id"] for f in priority[:MAX_PRIORITY_SUMMARY]) + ".\n")
    add(_findings_table(priority))

    add("## Persona red flags\n")
    add("| Persona | What to check | Automatic flags | Sources |\n|---|---|---|---|")
    for p in critique["personas"]:
        add(f"| {p['name']} | {_cell(p['check'])} | {_cell('; '.join(p.get('auto_flags', []))) or '-'} | {_src(p['sources'])} |")
    add("")

    add("## Minor notes (P2-P3)\n")
    add(_findings_table(minor))

    add("## Story and readiness review\n")
    add("Story is scored 0-4 per dimension before the slides; readiness comes from asking the speaker "
        "(Presentation Critique Flow in the Presentation Brain vault).\n")
    for group, title in (("story", "Story dimension"), ("readiness", "Readiness item")):
        dims = critique["story"]["dimensions"] if group == "story" else readiness["dimensions"]
        if not dims:
            continue
        add(f"| {title} | Question | Score | Note | Sources |\n|---|---|---|---|---|")
        for d in dims:
            value, note = j[group].get(d["name"], ("not scored", ""))
            shown = f"{value} / 4" if isinstance(value, int) else value
            add(f"| {d['name']} | {_cell(d['question'])} | {shown} | {_cell(note) or '-'} | {_src(d['sources'])} |")
        add("")

    add("## Slide heuristics\n")
    add("Each heuristic is scored 0-4; only 7 and 10 may be n/a for a live talk (Usability Heuristics for Slides in the vault).\n")
    add("| # | Heuristic | Slide translation | Evidence collected | Score |\n|---|---|---|---|---|")
    for h in critique["heuristics"]:
        value, _ = j["heuristics"].get(h["n"], ("not scored", ""))
        shown = f"{value} / 4" if isinstance(value, int) else value
        add(f"| {h['n']} | {h['name']} | {_cell(h['slide_translation'])} | {_cell('; '.join(h['evidence'])) or '-'} | {shown} |")
    add("")

    add("## Cut plan\n")
    if time["cut_plan"]:
        add("Cut whole modules, never speak faster (Cutting a Talk When Time Is Slashed in the vault).\n")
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
    add("Related vault notes: Presentation Myths and Folklore; Time Budgets, Speaking Rate, and Constrained Formats; "
        "Ballroom, Conference Room, and Handout Slide Density by Forum.\n")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Render a critique JSON as a Markdown report with sources.")
    parser.add_argument("--critique", required=True, help="critique JSON from score_critique.py")
    parser.add_argument("--judgment", help="judgment JSON with story, readiness, and heuristic scores and strengths")
    parser.add_argument("--out", help="write Markdown here instead of stdout")
    args = parser.parse_args(argv)
    try:
        critique = pa.load_json(pa.local_file(args.critique, pa.MAX_DECK_BYTES))
        errors = pa.check_schema(critique, pa.load_schema("critique.schema.json"))
        if errors:
            raise pa.AdapterError("invalid critique JSON: " + "; ".join(errors[:5]))
        judgment = pa.load_json(pa.local_file(args.judgment, pa.MAX_TEXT_BYTES)) if args.judgment else None
        report = render(critique, judgment=judgment)
    except pa.AdapterError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    pa.write_output(report, args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
