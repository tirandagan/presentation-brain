# Presentation Brain Adapter Plan

Status: implemented (adapter v1.0.0, 2026-12-08). Registered in `references/adapter-manifest.json`.

## Raw Input Types

- Operator-supplied decks (PPTX, Keynote, Google Slides, PDF exports, HTML slides), speaker notes, scripts, outlines, and rehearsal recordings or transcripts
- Official TED, TEDx, conference, and university talk pages, transcripts, and recordings of exemplar speakers, indexed by URL and date, never re-hosted
- Canonical primary works on rhetoric, story, slide design, information design, and delivery (books, essays, and lectures by their original authors)
- impeccable design skill references (versioned; cite as 'impeccable v4.13.2 reference/<file>.md', never a local path)

## Implementation

Python 3 standard library only, offline, deterministic, and credential-free. Remote URLs are refused.

| Role | Script | What it does |
|---|---|---|
| Importer | `scripts/import_deck.py` | Reads `.pptx` (zipfile + XML) and Markdown decks: slide order, titles, body, bullet groups, notes, image alt text, charts, tables. Parses talk-track modules tagged `[core]`, `[support]`, `[optional]`; falls back to speaker notes |
| Synthesis | `scripts/score_critique.py` | Presentation Critique Flow checks as F1..Fn findings with P0-P3 severity and ledger sources; story and heuristic scores are judgment-required items |
| Synthesis | `scripts/plan_time_budget.py` | Word budget at 130 wpm (120-150), section split, format rules, Q&A buffer, and 100% / 50% / 25% cut plans |
| Synthesis | `scripts/scan_myths.py` | Ten sourced myths from `references/myth-registry.json`, matched per sentence |
| Renderer | `scripts/render_critique_report.py` | Markdown report in the critique flow's order; every source resolved to its ledger URL |

Pipeline:

```bash
python3 scripts/import_deck.py --deck deck.pptx --talk-track talk.md --out presentation.json
python3 scripts/score_critique.py --presentation presentation.json --brief brief.json --out critique.json
python3 scripts/render_critique_report.py --critique critique.json --out critique.md
```

Schemas live in `references/schemas/`. Fixtures (synthetic, fictional company) live in `tests/fixtures/`. Tests are in `tests/test_adapter.py`, run by `tests/test_pipeline.py`.

Not yet supported: Keynote and Google Slides directly (export to `.pptx` first), PDF decks, audio or video rehearsal recordings, and color-contrast measurement from rendered slides.

## Required Implementation

- Define one schema per raw input type.
- Build at least one real domain importer or ingestion path.
- Build one domain-specific synthesis module.
- Build one report renderer with source citations.
- Add sanitized fixtures and tests for every supported input type.

## Safety Refusals

- No unsourced claim about what makes presentations effective; tag every principle with a source and a confidence level
- No fabricated or misattributed quotes from speakers, authors, or talks; verify exact text against the transcript or primary work, or label it as paraphrase
- No re-hosting of talk transcripts, book chapters, Tufte figures, NN/g paid reports, or slide decks; summaries, links, and short verified quotes only
- No one-size-fits-all rule (e.g. 'never use bullets', '10/20/30', 'one idea per slide') presented as universal; state the boundary conditions and the forum it fits
- No neuromyth or debunked finding stated as fact (7-38-55, power-posing hormones, oxytocin storytelling, triune or left/right brain, fixed 10-minute attention span)
- No credentials, client confidential decks, or private recordings in repo artifacts
- No account mutation or auto-publishing in V1; advisory read-only critique and drafting

## Completion Gate

Met for v1: a domain importer, synthesis modules, a report renderer, fixtures for every supported input type, and tests for importer, synthesis, rendering, malformed input, and missing credentials.
