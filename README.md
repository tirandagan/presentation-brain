# Presentation Brain

<p align="center">
  <img src="assets/svg/hero-frontispiece.svg" alt="Presentation Brain editorial frontispiece" width="100%"/>
</p>

Presentation Brain is an evidence-gated Obsidian brain for Storytelling-first presentation craft: narrative structure, talk-track writing, speaker delivery, and slides used as props, learned from the world's best TED, keynote, academic, and technical speakers (weighted toward those who use slides masterfully), adaptable from minimalist one-image slides to content-rich decks carried by a strong talk track, tuned to audience, forum, and time allotted, and grounded in rhetoric, narrative research, information design (Tufte), usability research (Nielsen Norman Group), impeccable's design principles, and delivery science.

**Current maturity:** scaffolded. This repo is not market-ready until research,
domain adapters, demo verification, audit, and release gates pass.

It ships two artifacts:

- `assets/template-brain/` - the distributable Obsidian vault.
- `SKILL.md` plus `scripts/` - the agent-facing operating layer.

## Buyer

Speakers, founders, executives, consultants, educators, and researchers who are creating a new presentation or reshaping an existing one and want sourced, style-aware guidance on story, talk track, slides, data graphics, and delivery, plus a candid critique fitted to their audience, forum, and time slot.

## Outputs

- Presentation Brief and Audience-Forum-Time Fit Card
- Story Spine and Big-Idea Statement with chosen narrative structure
- Talk Track (script or beat sheet) with per-section time budget
- Slide-by-Slide Storyboard marking which beats get a slide, prop, or demo and in what style
- Presentation Critique Report: story-first scoring, slide heuristics, F1..Fn findings with P0-P3 severity, and sourced rewrite suggestions
- Visual Design and Data-Graphic Audit (Tufte, graphical perception, NN/g, and impeccable checklist)
- Slide Design System Card: type scale, color roles, grid, contrast, and chart rules for projection vs handout
- Time Budget and Cut Plan
- Style Match Card: closest exemplar speakers and what to borrow from each
- Rehearsal Plan and Q&A Prep Sheet
- Myth-Check Report
- Exemplar Talk Dossiers: how the world's best speakers use, or skip, slides

## Quick Start

```bash
python3 -m pip install -e .
presentation-brain demo
presentation-brain lint --vault examples/sample-vault
presentation-brain report --vault examples/sample-vault --html-only
```

To create a client vault:

```bash
presentation-brain new acme --client-name "Acme Co" --owner "Tiran Dagan" --out-dir ~/presentation-brain-vaults
presentation-brain ingest --vault ~/presentation-brain-vaults/acme --file tests/fixtures/sample-source.md
presentation-brain synthesize --vault ~/presentation-brain-vaults/acme
presentation-brain visuals --vault ~/presentation-brain-vaults/acme
presentation-brain report --vault ~/presentation-brain-vaults/acme --html-only
presentation-brain next --vault ~/presentation-brain-vaults/acme
```

## Boundaries

V1 is advisory and read-only. It does not mutate accounts, systems, books,
pipelines, publishing tools, customer records, or live production data.

Domain claims are release-blocked until `references/current-requirements.md`,
`references/market-research.md`, `references/source-map.md`, and
`references/source-ledger.json` contain dated source material from trustworthy
sources.

## Maturity Gates

1. Scaffolded: product shell, vault, source pack, scripts, tests, and demo exist.
2. Researched: dated trustworthy sources replace placeholder research.
3. Domain-adapted: real domain importer, synthesis, reports, fixtures, and tests exist.
4. Demo-verified: sample vault regenerates deterministically and reports cite sources.
5. Market-ready: audit score is at least 90 with no critical failures.

Scores are capped by maturity. A scaffold cannot become market-ready by edited
markdown alone.

## Research Policy

Use official, primary, or vendor documentation first. Use market or practitioner
sources only as supporting evidence. Do not treat blog roundups or AI summaries
as primary truth. Record evidence in `references/source-ledger.json`; prose-only
research notes do not satisfy the gate.

## Release

```bash
python3 scripts/package_release.py --version 0.1.0
python3 scripts/package_release.py --version 1.0.0 --release-type market-ready
```

Release packaging scans for secrets, local paths, symlinks, untracked drift,
and unsafe ZIP entries before writing `dist/RELEASE_MANIFEST.json` and
`dist/SHA256SUMS`. Market-ready packaging also runs `scripts/audit_brain.py`.
