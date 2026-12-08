# Changelog

## 0.1.0 - 2026-12-08

- Scaffolded the Presentation Brain with Brainstein 3.0.1 (content type, fable-grade profile): 116 canon targets and 42 index-aligned concept folds.
- Captured 185 dated sources in `references/source-ledger.json`, covering 116 of 116 canon targets plus market evidence. Verified with a fresh-context sample check and a full URL, DOI, and PDF sweep, recorded in `wiki/sources/research-pack-2026-12-08.md`.
- Wrote the vault: concept notes, exemplar talk dossiers, questions, gaps, flows, and experiments, each citing ledger sources.
- Added 25 domain declarative evals (critique rubric, slide density by forum, time budgets and cut plans, myth detection).
- Added the domain adapter: `import_deck.py` (pptx and Markdown decks, talk tracks), `plan_time_budget.py`, `scan_myths.py` with `references/myth-registry.json`, `score_critique.py`, and `render_critique_report.py`, plus schemas, fixtures, and `tests/test_adapter.py`.
