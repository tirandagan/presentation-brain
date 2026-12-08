# Source Map

## Raw Sources

- Operator-supplied decks (PPTX, Keynote, Google Slides, PDF exports, HTML slides), speaker notes, scripts, outlines, and rehearsal recordings or transcripts
- Official TED, TEDx, conference, and university talk pages, transcripts, and recordings of exemplar speakers, indexed by URL and date, never re-hosted
- Canonical primary works on rhetoric, story, slide design, information design, and delivery (books, essays, and lectures by their original authors)
- impeccable design skill references (versioned; cite as 'impeccable v4.13.2 reference/<file>.md', never a local path)

## Enrichment Sources

- Peer-reviewed research on multimedia learning, cognitive load, assertion-evidence slides, graphical perception, narrative transportation, speech anxiety, gesture, prosody, and eye contact
- Nielsen Norman Group articles and free research summaries on heuristics, visual hierarchy, scanning, cognitive load, chart choice, and plain language
- Edward Tufte's books, essays, and edwardtufte.com presentation advice
- Official speaker guidelines and format rules from TED, TEDx, Three Minute Thesis, PechaKucha, Ignite, and Toastmasters
- Accessibility standards and vendor guidance for presentations (W3C WAI, WCAG 2.2, Microsoft PowerPoint accessibility)

## Import Strategy

- Copy raw source files into `.raw/sources/`.
- Record path, hash, retrieval date, owner, and source type.
- Record external research sources in `references/source-ledger.json`.
- Record implemented schemas and adapters in `references/adapter-manifest.json`.
- Create a source note under `wiki/sources/`.
- Link affected entities, workflows, and deliverables.
