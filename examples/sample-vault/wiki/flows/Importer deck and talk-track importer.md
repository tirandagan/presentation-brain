---
generated_by: "brainstein"
type: "flow"
title: "Importer deck and talk-track importer"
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
  - "[[wiki/flows/_index|Flows Hub]]"
source_urls: []
---

# Importer deck and talk-track importer

## Adapter Evidence

This importer note was folded from `references/adapter-manifest.json`, section `importers`.

- name: `deck and talk-track importer`
- path: `scripts/import_deck.py`
- inputs: pptx, markdown deck, talk track
- description: `Reads .pptx with zipfile + XML (slide order, titles, body, bullet groups, speaker notes, image alt text, charts, tables) and Markdown decks; parses talk-track modules and tags; falls back to speaker notes. Rejects DTDs, zip bombs, remote URLs, and unsupported formats.`


## Manifest Backlink

- Adapter manifest: `references/adapter-manifest.json`

## Related

- [[Dashboard]]
- [[Synthesis Workflow]]
- [[Reporting Workflow]]
