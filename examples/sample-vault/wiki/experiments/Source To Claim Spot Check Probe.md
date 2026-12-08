---
type: "experiment"
title: "Source To Claim Spot Check Probe"
domain: "Storytelling-first presentation craft: narrative structure, talk-track writing, speaker delivery, and slides used as props, learned from the world's best TED, keynote, academic, and technical speakers (weighted toward those who use slides masterfully), adaptable from minimalist one-image slides to content-rich decks carried by a strong talk track, tuned to audience, forum, and time allotted, and grounded in rhetoric, narrative research, information design (Tufte), usability research (Nielsen Norman Group), impeccable's design principles, and delivery science"
status: "active"
created: "2026-05-16"
updated: "2026-05-16"
tags:
  - "domain/storytelling-first-presentation-craft-narrative-structure-talk-t"
  - "type/experiment"
  - "confidence/practitioner"
confidence: "practitioner"
related:
  - "[[Claim Verification Flow]]"
  - "[[Research Refresh Flow]]"
  - "[[Provenance Trace Policy]]"
  - "[[Answer Engine Citability Policy]]"
  - "[[Uncertainty Eval Policy]]"
  - "[[Evidence Coverage Not Yet Verified]]"
  - "[[Source Intake Workflow]]"
  - "[[Source Manifest Guide]]"
  - "[[Presentation Myths and Folklore]]"
  - "[[Health Scorecard]]"
source_urls:
  - "https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/skill/reference/critique.md"
  - "https://www.ted.com/tedx/organizer-guide/prepare-speakers-and-program"
  - "https://doi.org/10.1177/0956797614553946"
  - "https://doi.org/10.1177/0956797616658563"
  - "https://doi.org/10.1177/1745691615600138"
  - "https://wwnorton.com/books/9781324001560"
  - "https://www.isca-archive.org/interspeech_2006/yuan06_interspeech.html"
  - "https://www.chapman.edu/wilkinson/research-centers/babbie-center/_files/2025/2026-Fear-Study-Key-Findings.pdf"
  - "https://www.beautiful.ai/blog/study-reveals-beautiful-ai-presentation-tools-return-over-1b-in-annual-productivity-value"
---
# Source-to-Claim Spot-Check Probe

Confidence tag: practitioner. This falsifiable adversarial audit tests whether claims stored in `references/source-ledger.json`, `references/claim-ledger.md`, and vault wiki notes actually trace back to live, matching primary sources with zero invented figures, dead links, or silent edition mismatches. Its fresh-context isolation adapts impeccable's anti-anchoring verification principle (practitioner; src-072a) and TEDx empirical fact-checking standards (practitioner; src-081b).

## Hypothesis

When an adversarial verifier with fresh context (no shared authoring history with the research agents) samples at least 20% of `references/source-ledger.json` stratified across every track and fetches every sampled URL directly, the brain's source corpus will achieve high URL liveness, accurate bibliographic matching, and faithful claim representation—while surfacing any misrouted publisher IDs, edition mismatches, or unsupported numbers before release.

## Method

1. **Draw a stratified random sample across all corpus tracks.** Sample at least 20% of entries in `references/source-ledger.json` (minimum 25-40 sources per audit wave), stratified across exemplar speakers, keynotes, storytelling books, slide design books, information design and usability references, delivery research, and market statistics (such as mkt-01 and mkt-09). Include at least five vault wiki notes that cite sampled IDs to verify end-to-end note-to-ledger-to-URL traceability.
2. **Isolate the verifier in a fresh session.** Give the adversarial verifier only the sampled rows (`id`, `title`, `url`, `source_type`, `claims`) without the original researcher's scratchpad or synthesis notes, preventing confirmation and anchoring bias (practitioner; src-072a).
3. **Fetch every sampled URL and execute a three-part audit.** For each entry, fetch the live URL (or official DOI/CrossRef metadata when a publisher blocks automated curl requests) and judge:
   - **(a) Liveness:** does the URL resolve cleanly (no 404, parked domain, or soft-error catalog page)?
   - **(b) Work match:** does the fetched page match the exact stated title, author, edition, ISBN, and publication year? Watch specifically for publisher catalog IDs that silently route to a different book or a newer anniversary/revised edition than cited.
   - **(c) Claim fidelity:** are all recorded claims fair to the source, with every quantitative figure verified verbatim against the primary PDF, paper, or page (for example, checking the 164/196/236 WPM figures in src-036e, the 28.9% and #51 public-speaking fear figures in mkt-01, and the November 2025 survey sample of 550 users in mkt-09) and with zero distortions of chart/data context (practitioner; src-061c)?
4. **Assign strict three-tier verdicts.** Grade each sampled entry:
   - `PASS`: URL resolves, work/edition/year match, and claims are faithful with appropriate confidence tags (for example, vendor surveys like mkt-09 tagged `contested`, and overturned findings flagged via the large replication src-042f, the p-curve analysis src-042g, and the critical review src-042h).
   - `FIX`: minor mismatch such as wrong edition, year, subtitle, or a cleaner canonical URL; supply the verified correction.
   - `FAIL`: dead URL, wrong work behind the URL, or fabricated/distorted claim or figure; supply a fetched, confirmed replacement URL when available.
5. **Reconcile findings through vault governance.** Route every `FIX` and `FAIL` through [[Claim Verification Flow]] and [[Research Refresh Flow]], update `references/source-ledger.json` and affected vault notes, and re-run `scripts/lint_vault.py` and `scripts/audit_brain.py --json`.

## Measures

- **PASS / FIX / FAIL counts and rates** across the full stratified sample and broken down by track.
- **Fabricated-figure rate:** count of numeric claims that cannot be verified in the primary fetched source (target: 0).
- **Wrong-work / dead-URL rate:** count of URLs returning 404 or resolving to a different work or unrelated catalog record.
- **Edition/year drift rate:** count of `FIX` verdicts caused by linking a different edition or year than stated in the ledger title.
- **End-to-end citation match:** percentage of sampled wiki-note citations whose ledger IDs exist in `references/source-ledger.json` and whose `source_urls` frontmatter matches the canonical ledger URL.

## Success threshold

- Zero fabricated figures or invented quotes (0% hallucination rate).
- Initial sample `FAIL` rate <= 5%, and post-remediation `FAIL` rate = 0% after every `FAIL` and `FIX` is corrected and re-fetched.
- 100% end-to-end citation match between sampled wiki notes, `references/source-ledger.json`, and `references/claim-ledger.md`, verified by the auditor (`scripts/audit_brain.py --json` validates the ledger itself but does not check note-to-ledger or claim-ledger citation matching).
- Any track with a `FAIL` rate > 10% triggers a full 100% audit of that track before marking the brain market-ready (see [[Health Scorecard]] and [[Evidence Coverage Not Yet Verified]]).

## Risks and confounds

- **Publisher bot challenges and rate limits:** Academic and trade publishers (for example APA, OUP, APS, and HarperCollins, per the ledger notes on src-004a, src-004b, src-042d, and src-044a) sometimes block raw HTTP clients with JavaScript challenges, HTTP 403 refusals, or HTTP 429 rate limits. Never bypass anti-bot challenges; verify DOI targets through official public metadata APIs (such as CrossRef) or documented archival records, and mark unverifiable claims honestly.
- **Paywalled books and full-text papers:** A publisher catalog page confirms bibliographic identity (title, author, edition, ISBN, year) and summary scope, not every page-level claim inside a book. Distinguish bibliographic verification from full-text claim verification in the audit notes (see [[Provenance Trace Policy]] and [[Uncertainty Eval Policy]]).
- **Link rot after audit:** Live web URLs can move or change editions over time. Pair this spot-check with periodic runs of [[Research Refresh Flow]] and capture immutable raw artifacts for critical reports via [[Source Intake Workflow]].

## Sources

- `src-072a` (impeccable v4.13.2 independent review invariant to prevent anchoring bias; practitioner)
- `src-081b` (TEDx Organizer Guide empirical fact-checking discipline; practitioner)
- `src-042f`, `src-042g`, `src-042h` (replications and critical reviews illustrating why source verification must check follow-up literature; evidence-based)
- `src-061c` (Alberto Cairo's five chart-distortion checks for verifying data claims; practitioner)
- `src-036e` (Yuan, Liberman, & Cieri PDF benchmark for verbatim numeric verification: 164/196/236 WPM; evidence-based)
- `mkt-01` (Chapman University 2026 Fear Study PDF benchmark: 28.9%, #51; evidence-based)
- `mkt-09` (Beautiful.ai productivity study benchmark illustrating contested vendor survey scrutiny; contested)

## Related

- [[Claim Verification Flow]]
- [[Research Refresh Flow]]
- [[Provenance Trace Policy]]
- [[Answer Engine Citability Policy]]
- [[Uncertainty Eval Policy]]
- [[Evidence Coverage Not Yet Verified]]
- [[Source Intake Workflow]]
- [[Source Manifest Guide]]
- [[Presentation Myths and Folklore]]
- [[Health Scorecard]]
