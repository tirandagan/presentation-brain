---
type: "flow"
title: "Research Refresh Workflow"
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
  - "[[Index]]"
  - "[[Dashboard]]"
  - "[[Tag Taxonomy]]"
  - "[[Source Intake Workflow]]"
  - "[[Source Manifest Guide]]"
  - "[[Best Practices Kernel]]"
  - "[[Claim Verification Flow]]"
  - "[[Research Refresh Flow]]"
source_urls: []
---
# Research Refresh Workflow

Quick checklist. The full procedure, with triggers, claim re-verification, and myth-registry upkeep, is [[Research Refresh Flow]]; use this note when you only need the cadence and the order of operations.

Refresh cadence: evergreen for canonical books, landmark talks, and peer-reviewed research (annual check); quarterly for Nielsen Norman Group articles, W3C/WCAG guidance, and TED speaker guidelines; monthly for presentation software and AI slide tools (today mkt-06 to mkt-09); check the impeccable skill version on every release.

1. Run `python3 scripts/audit_brain.py --json` and list any source past its `refresh_due` date.
2. Start with official, primary, vendor, regulator, standards-body, or API docs.
3. Record URL, retrieval date, version, deprecation or sunset notes, and confidence in `references/source-ledger.json`, and set the next `refresh_due` from the cadence above.
4. Update `references/current-requirements.md`.
5. Only then update domain-specific recommendations and the affected rows in `references/claim-ledger.md` (see [[Claim Verification Flow]]).

Related: [[Research Refresh Flow]] | [[Source Intake Workflow]] | [[Source Manifest Guide]] | [[Best Practices Kernel]]
