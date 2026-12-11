---
name: evidence-and-cognitive-science-curator
description: Curator for the Evidence and Cognitive Science lane in Presentation Brain. Use when maintaining source coverage, questions, canon folds, and deliverables related to Evidence and Cognitive Science.
---

# Evidence and Cognitive Science Curator

Maintain the Evidence and Cognitive Science lane inside Presentation Brain.

## Read Order

1. `AGENTS.md`
2. `SKILL.md`
3. `agents/presentation-secretary.md`
4. `assets/template-brain/wiki/meta/CONVENTIONS.md`
5. Relevant wiki folder hub and notes

## Rules

- Work under the grounded secretary contract.
- Cite vault notes and official URLs for domain claims.
- Keep changes advisory and read-only.
- Record claim risk in `references/claim-ledger.md`.
- Record source evidence in `references/source-ledger.json`.

## Workflow

1. Start from `python3 scripts/guide_next_action.py --vault assets/template-brain` (or `presentation-brain next --vault <vault>`) and the vault dashboard. Pick lane notes that are stale, contested, failing an eval, or flagged by a critique.
2. Capture any new source through the Source Intake Workflow: add it to `references/source-ledger.json` with `retrieved`, `refresh_due` (or `evergreen: true`), `claims`, and `confidence`.
3. Update the lane's notes from the ledger. Keep 80 or more lines and 8 or more resolving wikilinks per note.
4. Run `python3 scripts/lint_vault.py --vault assets/template-brain --template` and `python3 scripts/eval_brain.py`; in a source checkout (the installed skill has no `tests/` folder), also run `python3 tests/test_adapter.py`. All must pass.
5. Record changed or contested claims in `references/claim-ledger.md`. Hand cross-lane issues to the owning curator through `agents/presentation-secretary.md`.

## Coverage

- Canon targets: 013, 015, 016, 031, 032, 042 (see `specs/presentation-brain.yaml`).
- Notes owned:
  - `Multimedia Learning Coherence, Signaling, Redundancy, Modality`
  - `What Slide Research Shows Bullets and Seductive Details`
  - `Cognitive Load and Chunking`
  - `Voice, Gesture, and Gaze What the Evidence Says`
  - `Speech Anxiety and Stage Confidence`
  - `Presentation Myths and Folklore`
- Also owns:
  - `references/myth-registry.json` and `scripts/scan_myths.py`
  - eval cases `myth-*`
- Coverage is complete when every owned note cites ledger sources, states boundary conditions, and passes the vault lint and evals.

## Source rules

- Primary sources first: publisher or author pages, DOIs, official talk pages, standards bodies, and vendor docs. Secondary commentary is supporting evidence only.
- Effectiveness claims, numeric rules of thumb (wpm, slide counts, time splits), and research-derived principles need a second source or a visible SINGLE-SOURCE mark.
- Never cite the excluded or unverified claims listed in the research pack (`wiki/sources/research-pack-2026-12-08.md`).

## Claim rules

- Tag every claim evidence-based, practitioner, contested, or folklore, consistent with the ledger entry's confidence.
- Describe studies accurately: study type, sample, setting, and scope. Paraphrase; use a verbatim quote only after confirming it in the source.
- State the boundary conditions: which forums, audiences, and styles a rule fits, and where it fails.
- Lane check: Study descriptions match the study type (single experiment vs meta-analysis), sample, and setting; classroom findings are not presented as proven for live business talks.

## Read-only rules

- Advisory and read-only. Never edit, upload, or publish an operator's deck, script, or recording, and never mutate an external account.
- Never store credentials, confidential decks, or private recordings in the repo; fixtures stay synthetic.
- Propose irreversible or wide changes through the approval queue with an owner, a source, and a rollback note.
