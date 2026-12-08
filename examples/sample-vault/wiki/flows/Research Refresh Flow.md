---
type: "flow"
title: "Research Refresh Flow"
domain: "Storytelling-first presentation craft: narrative structure, talk-track writing, speaker delivery, and slides used as props, learned from the world's best TED, keynote, academic, and technical speakers (weighted toward those who use slides masterfully), adaptable from minimalist one-image slides to content-rich decks carried by a strong talk track, tuned to audience, forum, and time allotted, and grounded in rhetoric, narrative research, information design (Tufte), usability research (Nielsen Norman Group), impeccable's design principles, and delivery science"
status: "active"
created: "2026-05-16"
updated: "2026-05-16"
tags:
  - "domain/storytelling-first-presentation-craft-narrative-structure-talk-t"
  - "type/flow"
  - "confidence/practitioner"
confidence: "practitioner"
related:
  - "[[Claim Verification Flow]]"
  - "[[Research Refresh Workflow]]"
  - "[[Source Intake Workflow]]"
  - "[[Source Manifest Guide]]"
  - "[[Source To Claim Spot Check Probe]]"
  - "[[Health Scorecard]]"
  - "[[Weekly Report]]"
  - "[[Memory Governance Policy]]"
  - "[[Provenance Trace Policy]]"
  - "[[Corpus Scope Policy]]"
  - "[[Effectiveness of AI-generated decks and AI rehearsal coaches compared with human]]"
  - "[[What Current Official Source Resolves The Highest Risk Claim]]"
source_urls:
  - "https://doi.org/10.1177/0956797610383437"
  - "https://doi.org/10.1177/0956797614553946"
  - "https://doi.org/10.1177/0956797616658563"
  - "https://doi.org/10.1177/1745691615600138"
  - "https://www.w3.org/TR/WCAG22/"
  - "https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/skill/SKILL.src.md"
  - "https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/skill/reference/critique.md"
  - "https://www.chapman.edu/wilkinson/research-centers/babbie-center/_files/2025/2026-Fear-Study-Key-Findings.pdf"
  - "https://support.microsoft.com/en-us/powerpoint/rehearse-your-slide-show-with-speaker-coach"
  - "https://support.microsoft.com/en-us/powerpoint/copilot/create-a-new-presentation-with-copilot-in-powerpoint"
  - "https://workspaceupdates.googleblog.com/2025/11/workspace-nano-banana-pro.html"
  - "https://www.beautiful.ai/blog/study-reveals-beautiful-ai-presentation-tools-return-over-1b-in-annual-productivity-value"
---
# Research Refresh Flow

Confidence tag: practitioner. This flow keeps the brain's source ledger, claim ledger, myth registry, and vault notes current over time. Presentation craft mixes slow-moving classical and cognitive foundations with fast-moving standards, replications, and AI slide tooling; refresh cadence must match each source class rather than treating every citation as equally durable.

## Trigger

Run this flow when:
- `scripts/audit_brain.py --json` reports one or more sources past their `refresh_due` date in `references/source-ledger.json`.
- A major replication, meta-analysis, accessibility standard update (such as a new WCAG release succeeding src-029b), or annual benchmark survey (such as a new wave of the Chapman Survey of American Fears succeeding mkt-01) is published.
- An upstream tool or design reference pinned by version changes—such as PowerPoint Speaker Coach (mkt-06), PowerPoint Copilot (mkt-07), Google Slides AI features (mkt-08), vendor ROI claims (mkt-09), or a new release of the impeccable design skill (src-028, src-072a).
- A dead URL, edition drift, or mislinked work surfaces during [[Source To Claim Spot Check Probe]].

## Inputs

- `references/source-ledger.json` (with `retrieved`, `refresh_due` or `evergreen`, `confidence`, and `url` per source) and `references/claim-ledger.md`.
- `references/myth-registry.json` and the current audit output from `scripts/audit_brain.py --json`.
- Immutable source snapshots in `.raw/` and the governance rules in [[Memory Governance Policy]], [[Corpus Scope Policy]], and [[Provenance Trace Policy]].

## Steps

1. **Audit freshness and triage by decay rate.** Run `scripts/audit_brain.py --json` and `scripts/lint_vault.py` to list overdue `refresh_due` entries, broken links, and unverified seeds. Group overdue entries into three refresh tiers (practitioner):
   - Fast-moving (30-90 day cadence): AI slide generators, rehearsal coaches, and vendor productivity studies (mkt-06, mkt-07, mkt-08, mkt-09) plus versioned external design skills (src-028, src-072a).
   - Periodic (quarterly cadence, matching the ledger's three-month `refresh_due` dates): Nielsen Norman Group articles, W3C/WCAG guidance (src-029b), TED speaker guidelines, platform organizer guides, and dated surveys such as Chapman's fear study (mkt-01).
   - Stable canon (annual check, per the ledger's refresh cadence for `evergreen` sources): foundational books, classic speeches, and peer-reviewed papers, checked primarily for URL liveness, newer editions, and major replications.
2. **Fetch official URLs and check for liveness, edition drift, or retractions.** For each due entry, fetch the official URL in a clean context. Confirm the page resolves cleanly, matches the stated title, author, edition, and year, and still supports every recorded claim. Replace dead links with verified official publisher pages or Internet Archive snapshots, never with unverified secondary blogs.
3. **Scan for replications, meta-analyses, and conflicting evidence.** For empirical findings, check whether newer replications or critical reviews alter confidence—just as large-sample replication (src-042f) and p-curve analysis (src-042g) overturned the hormonal claims of the original power-posing study (src-042e), and critical review undermined oxytocin-trust claims (src-042h). When an independent study contradicts an existing note, move the claim to `contested` and preserve both sides.
4. **Capture new immutable raw material when adding or replacing sources.** When a refresh adds a new official report, PDF, or release document, ingest it via [[Source Intake Workflow]] and `scripts/ingest_source.py` so `.raw/` hashes and [[Source Manifest Guide]] stay intact. Never edit or delete prior files inside `.raw/`.
5. **Re-run claim verification on affected vault notes.** Route every changed or newly disputed claim through [[Claim Verification Flow]]. Update `references/source-ledger.json` (`retrieved`, `refresh_due` or `evergreen`, `url`, `claims`, `confidence`), update `references/claim-ledger.md`, and mirror any new debunked claims into `references/myth-registry.json` so `scripts/scan_myths.py` catches them automatically.
6. **Propagate changes to dependent notes and gaps.** Update affected concept, exemplar, and gap notes (for example, [[Effectiveness of AI-generated decks and AI rehearsal coaches compared with human]] or [[What Current Official Source Resolves The Highest Risk Claim]]). Keep version strings explicit when citing living skills (such as impeccable v4.13.2 in src-028 and src-072a).
7. **Re-verify the entire brain before closing the refresh.** Run `scripts/lint_vault.py`, `scripts/audit_brain.py --json`, `scripts/eval_brain.py`, and the test suite (`tests/test_pipeline.py`). Record the refresh summary in [[Weekly Report]], [[Health Scorecard]], and [[log|Log]].

## Outputs

- Updated `references/source-ledger.json` with refreshed dates, verified URLs, and current confidence ratings.
- Updated `references/claim-ledger.md` and `references/myth-registry.json` aligned with the latest evidence.
- Clean pass from `scripts/audit_brain.py --json`, `scripts/lint_vault.py`, and `scripts/eval_brain.py`.
- Dated refresh entry in [[Weekly Report]] and [[Health Scorecard]].

## Guardrails

- **Boundary condition:** Classic rhetoric and historical speeches rarely change content, so do not churn stable canon notes on a short timer—focus frequent refresh effort on tool claims, vendor surveys, annual statistics, and active scientific debates.
- Never silently overwrite a contested or outdated claim without preserving why the confidence changed.
- Treat vendor-sponsored productivity studies (such as mkt-09) as `contested` even after refresh unless corroborated by independent controlled research.
- Rollback: if a refresh introduces a broken link or an unverified downgrade, restore the prior `references/source-ledger.json` and `references/claim-ledger.md` from git history and re-run `scripts/audit_brain.py --json`.

## Related

- [[Claim Verification Flow]]
- [[Research Refresh Workflow]]
- [[Source Intake Workflow]]
- [[Source Manifest Guide]]
- [[Source To Claim Spot Check Probe]]
- [[Health Scorecard]]
- [[Weekly Report]]
- [[Memory Governance Policy]]
- [[Provenance Trace Policy]]
- [[Corpus Scope Policy]]
- [[Effectiveness of AI-generated decks and AI rehearsal coaches compared with human]]
- [[What Current Official Source Resolves The Highest Risk Claim]]
