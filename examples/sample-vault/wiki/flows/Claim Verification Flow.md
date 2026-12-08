---
type: "flow"
title: "Claim Verification Flow"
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
  - "[[Presentation Myths and Folklore]]"
  - "[[Research Refresh Flow]]"
  - "[[Source To Claim Spot Check Probe]]"
  - "[[Source Intake Workflow]]"
  - "[[Source Manifest Guide]]"
  - "[[Provenance Trace Policy]]"
  - "[[Uncertainty Eval Policy]]"
  - "[[Answer Engine Citability Policy]]"
  - "[[Presentation Critique Flow (intake to story scoring to slide heuristics to prior]]"
  - "[[Which widely repeated presentation rules are evidence-based, which are practitio]]"
source_urls:
  - "https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/skill/reference/critique.md"
  - "https://www.ted.com/tedx/organizer-guide/prepare-speakers-and-program"
  - "https://doi.org/10.1037/h0024648"
  - "https://doi.org/10.1037/h0024532"
  - "https://archive.org/details/silentmessages00mehr"
  - "https://doi.org/10.1152/advan.00109.2016"
  - "https://doi.org/10.1177/0956797610383437"
  - "https://doi.org/10.1177/0956797614553946"
  - "https://doi.org/10.1177/0956797616658563"
  - "https://doi.org/10.1177/1745691615600138"
  - "https://www.isca-archive.org/interspeech_2006/yuan06_interspeech.html"
  - "https://wwnorton.com/books/9781324001560"
---
# Claim Verification Flow

Confidence tag: practitioner. This flow defines how the brain audits any presentation-craft rule, empirical number, speaker attribution, or critique recommendation before it enters a wiki note, claim-ledger row, or talk track. Its core separation between independent review and deterministic checking adapts impeccable's critique invariant (src-072a) alongside TEDx empirical fact-checking discipline (src-081b).

## Trigger

Run this flow when:
- A new note, critique report, or rewritten talk track makes an effectiveness claim, cites a statistic, or attributes a rule to a speaker or study.
- A presentation script contains a popular rule of thumb that may be folklore or contested (such as 7-38-55, power-posing hormones, oxytocin storytelling, or an 8-second attention span).
- An existing vault note is flagged as single-source, stale, or inconsistent during [[Source To Claim Spot Check Probe]] or [[Research Refresh Flow]].

## Inputs

- The exact claim text and its target artifact (wiki note, critique report, talk track, or `references/claim-ledger.md` row).
- Candidate ledger entries in `references/source-ledger.json` and any immutable source captures in `.raw/`.
- The presentation myth registry (`references/myth-registry.json`) and [[Presentation Myths and Folklore]].
- The confidence and provenance rules in [[CONVENTIONS]], [[Tag Taxonomy]], [[Provenance Trace Policy]], and [[Answer Engine Citability Policy]].

## Steps

1. **Isolate the atomic claim and its boundary conditions.** Break compound statements into single testable propositions. Separate empirical claims (what studies measure) from practitioner guidance (what experienced speakers recommend) and state which forums, audiences, or formats the claim covers (practitioner; see [[Which widely repeated presentation rules are evidence-based, which are practitio|evidence vs. practitioner vs. folklore]]).
2. **Run deterministic myth screening first on scripts and decks.** When verifying a talk track or slide deck, run `scripts/import_deck.py` (if starting from `.pptx` or Markdown slides) and `scripts/scan_myths.py --presentation presentation.json` or `scripts/scan_myths.py --text-file talk.md`. Every hit returns a sourced myth ID, evidence summary, and replacement drawn from `references/myth-registry.json` (src-042a, src-042b, src-042c, src-042d, src-042f, src-042g, src-042h, src-036e).
3. **Trace the claim to a primary or official ledger source.** Locate the ledger ID in `references/source-ledger.json` and verify that the official URL resolves to the exact stated work, author, edition, and year. Never rely on a secondary blog summary when the primary paper, book, or official speech archive exists (practitioner; src-081b). If the source is not yet captured, route it through [[Source Intake Workflow]] and `scripts/ingest_source.py` before citing it.
4. **Verify numbers, quotes, and visual data context.** Check every figure against the primary source text—for example, confirming that empirical American English conversation averages about 164 WPM per speaker turn and 196 WPM across elapsed conversation rather than the 150 WPM textbook rule of thumb (evidence-based; src-036e). For chart-backed claims, check for Cairo's five distortion modes: poor design, dubious data, insufficient context, concealed uncertainty, or unsupported patterns (practitioner; src-061c). Paraphrase unless a short verbatim quote (under 15 words) has been checked directly against the fetched source.
5. **Check replication status and counter-evidence.** Before tagging any empirical claim `evidence-based`, search for replications, meta-analyses, or critical reviews. A small initial study (such as power posing, src-042e) cannot stay `evidence-based` once a larger replication finds no hormonal effect (src-042f) and p-curve analysis finds no evidential value (src-042g). Likewise, oxytocin-trust storytelling claims must be downgraded to `folklore` in light of critical review evidence (src-042h), and Mehrabian's 7-38-55 formula remains `folklore` whenever generalized beyond implicit feelings and attitudes (src-042a, src-042b, src-042c).
6. **Assign the confidence tier and second-source status.** Apply the vault's four-tier confidence taxonomy:
   - `evidence-based`: supported by empirical, replicated, or standards-body evidence with stated boundary conditions (for example, Bradbury's lecture-attention review, src-042d).
   - `practitioner`: grounded in named practitioner craft or editorial rules without controlled experimental proof.
   - `contested`: trustworthy sources disagree or replication results conflict; keep both sides visible.
   - `folklore`: debunked or misapplied popular advice; never present as fact, and attach a sourced replacement.
   Mark effectiveness claims, numeric rules of thumb, and fast-moving tool claims as `SINGLE-SOURCE` in `references/claim-ledger.md` until a second independent trustworthy source is recorded (see [[Uncertainty Eval Policy]]).
7. **Separate independent verification from author anchoring.** When auditing high-stakes claims or running [[Source To Claim Spot Check Probe]], verify the URL and source claims in a fresh context before comparing against the author's summary, mirroring impeccable's rule against anchoring bias (practitioner; src-072a).
8. **Record the verdict and run vault checks.** Update the note's frontmatter `confidence`, `tags`, and `source_urls`, record the verified row in `references/claim-ledger.md`, and run `scripts/lint_vault.py` and `scripts/audit_brain.py --json` to confirm citation health and graph integrity.

## Outputs

- A verified claim carrying an explicit confidence tag (`evidence-based`, `practitioner`, `contested`, or `folklore`), boundary conditions, and ledger source IDs.
- Updated `references/claim-ledger.md` row showing verdict and `SINGLE-SOURCE` vs. corroborated status.
- For decks and scripts: JSON myth-scan output from `scripts/scan_myths.py` with sourced replacements ready for [[Presentation Critique Flow (intake to story scoring to slide heuristics to prior|Presentation Critique Flow]].
- If evidence is absent: an explicit "no data" statement plus a linked gap or question note instead of speculation.

## Guardrails

- **Boundary condition:** This flow verifies domain claims and source fidelity; it does not replace audience judgment on taste or tone, which belongs in [[Presentation Critique Flow (intake to story scoring to slide heuristics to prior|Presentation Critique Flow]].
- Never state a `folklore` claim as fact, even when quoting a famous talk; attribute and tag it.
- Never fabricate citations, statistics, or speaker quotes. If a source cannot be fetched or confirmed, say so explicitly.
- Preserve `.raw/` as immutable source material and keep all verification runs advisory and read-only for external systems.
- Rollback: if a verification verdict proves mistaken, restore prior confidence tags and ledger entries from git history and log the correction.

## Related

- [[Presentation Myths and Folklore]]
- [[Research Refresh Flow]]
- [[Source To Claim Spot Check Probe]]
- [[Source Intake Workflow]]
- [[Source Manifest Guide]]
- [[Provenance Trace Policy]]
- [[Uncertainty Eval Policy]]
- [[Answer Engine Citability Policy]]
- [[CONVENTIONS]]
- [[Tag Taxonomy]]
