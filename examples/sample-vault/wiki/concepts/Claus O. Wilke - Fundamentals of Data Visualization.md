---
type: "concept"
title: "Claus O. Wilke - Fundamentals of Data Visualization"
domain: "Storytelling-first presentation craft: narrative structure, talk-track writing, speaker delivery, and slides used as props, learned from the world's best TED, keynote, academic, and technical speakers (weighted toward those who use slides masterfully), adaptable from minimalist one-image slides to content-rich decks carried by a strong talk track, tuned to audience, forum, and time allotted, and grounded in rhetoric, narrative research, information design (Tufte), usability research (Nielsen Norman Group), impeccable's design principles, and delivery science"
status: "active"
created: "2026-05-16"
updated: "2026-05-16"
tags:
  - "domain/storytelling-first-presentation-craft-narrative-structure-talk-t"
  - "type/concept"
  - "confidence/practitioner"
confidence: "practitioner"
related:
  - "[[Graphical Perception and Chart Choice]]"
  - "[[Data-Ink, Chartjunk, and Graphical Integrity]]"
  - "[[Small Multiples, Sparklines, and High-Resolution Evidence]]"
  - "[[Alberto Cairo - The Functional Art, The Truthful Art, and How Charts Lie]]"
  - "[[Colin Ware - Information Visualization Perception for Design]]"
  - "[[Tamara Munzner - Visualization Analysis and Design]]"
  - "[[Accessible Presentations]]"
  - "[[Typography, Color, and Layout for Projection]]"
  - "[[Visual and Data-Graphic Review Flow]]"
source_urls:
  - "https://clauswilke.com/dataviz/"
  - "https://www.edwardtufte.com/book/the-visual-display-of-quantitative-information/"
  - "https://doi.org/10.1080/01621459.1984.10478080"
  - "https://shop.elsevier.com/books/information-visualization/ware/978-0-12-812875-6"
  - "https://wwnorton.com/books/9781324001560"
  - "https://www.edwardtufte.com/book/beautiful-evidence/"
---
# Claus O. Wilke - Fundamentals of Data Visualization

**Confidence:** `practitioner` (src-065), grounded in graphical perception and scientific figure craft (src-019a, src-064).

Claus O. Wilke's *Fundamentals of Data Visualization: A Primer on Making Informative and Compelling Figures* (1st ed., 2019, O'Reilly Media; open author manuscript at clauswilke.com/dataviz/) offers a clear visual taxonomy of chart defects—**ugly**, **bad**, and **wrong**—alongside clean modern standards for color-vision-safe palettes, direct labeling, distributions, and small multiples (src-065). Its triage taxonomy is especially practical during presentation critiques because it separates harmless polish issues from figures that actively mislead an audience (src-065).

## Core ideas

- **The "ugly / bad / wrong" defect taxonomy (practitioner):** Wilke classifies problematic figures into three tiers: **ugly** (aesthetic problems, but otherwise clear and informative), **bad** (problems of perception—unclear, confusing, overly complicated, or deceiving, such as panels with misaligned y-axis scales), and **wrong** (problems of mathematics—objectively incorrect) (src-065).
- **Color-vision-deficiency-safe palettes by default (practitioner):** Scientific and business charts should avoid default rainbow or red-green categorical encodings, choosing perceptually uniform sequential scales and color-blind-safe categorical palettes paired with redundant shape or label cues (src-065, src-064).
- **Direct labeling and clean small multiples (practitioner):** Placing series names directly near lines or bars eliminates legend-lookup friction, while consistent multi-panel small multiples outperform spaghetti plots with eight tangled lines (src-065, src-017).
- **Honest distribution and uncertainty plotting (practitioner):** Rather than hiding distribution shape behind bare bar charts with tiny error whiskers, Wilke demonstrates cleaner alternatives (dot/strip plots, ridgelines, box/violin combos, shaded confidence bands) tailored to sample size and audience literacy (src-065).

## How to apply it

1. **Triage slide charts using ugly / bad / wrong.** Fix **wrong** figures (objectively incorrect math) and deceiving **bad** figures (truncated bars, inconsistent intervals, deceptive scales) immediately as P0, clean up the remaining **bad** figures next (P1—tangled spaghetti plots, unreadable tiny axis ticks, overloaded legends), and leave **ugly** polish for last when time is tight (src-065, src-061c).
2. **Swap rainbow and red-green palettes for accessible scales.** Use tested color-vision-safe palettes (such as Okabe-Ito or Viridis-style luminance-ordered scales) and verify figures under color-blindness simulation and grayscale before projecting (src-065, src-064). See [[Accessible Presentations]].
3. **Break spaghetti plots into clean small multiples.** Whenever more than 3–4 crossing lines fight for attention on a single slide chart, split them into aligned small multiples—showing faint gray background context lines behind each highlighted panel (src-065, src-021).
4. **Replace detached legends with direct series labels.** Label lines directly at their right endpoints and bars directly inside or beside the bar tips so listeners never look away from the data while you speak (src-065).
5. **Scale publication figures up for projection.** Because Wilke's examples target print and web articles, thicken line strokes, enlarge axis/direct labels, and trim secondary tick marks when adapting a paper figure to a projected slide (src-065). See [[Typography, Color, and Layout for Projection]].

## By forum and style

- **Technical, academic, and scientific talks:** Ideal core reference. Directly addresses distribution plots, uncertainty bands, multi-panel figures, and color-safe palettes needed in peer-reviewed and engineering forums (src-065).
- **Pre-reads, reports, and handouts:** Closest match to Wilke's publication-figure context; clean small multiples and nuanced distribution visuals shine at high print or PDF resolution (src-065).
- **Executive decision meetings:** The ugly / bad / wrong triage and direct-labeling discipline immediately clean up cluttered analyst decks without bogging executives down in academic notation (src-065).
- **Keynotes and persuasive stages:** Keep the "wrong" integrity floor and color-safe palettes, while simplifying complex distribution visuals (like ridgeline or multi-panel plots) into a single clear headline comparison (src-065).
- **Minimalist vs. content-rich styles:** Supports both—small multiples and direct labels keep content-rich figures calm, while color-safe restraint keeps minimalist charts accessible (src-065).

## Boundary conditions and critiques

- **Publication-first, not stage-first:** *Fundamentals of Data Visualization* teaches how to craft standalone figures for books, papers, and reports rather than how to pace live slide reveals, write talk tracks, or manage audience attention in a ballroom (src-065).
- **Scientific literacy assumptions:** Distribution encodings such as violin plots, ECDF curves, and ridgeline plots work wonderfully for technical audiences but require explicit verbal explanation—or simpler alternatives—for general executive rooms (src-065).
- **Practitioner handbook backed by perception norms:** While well-aligned with empirical graphical perception (src-019a, src-064), Wilke's book is a practical guide to figure craft rather than a report of new controlled presentation experiments (src-065).

## Use in critiques

Use Wilke's three-tier lens during [[Visual and Data-Graphic Review Flow]]:

- **P0 ("Wrong" or deceiving figure):** Objectively incorrect math (Wilke's "wrong"), or a deceptive scale, mismatched area encoding, or non-zero bar baseline distorting numeric truth (deceiving figures fall under Wilke's "bad") (src-065, src-017).
- **P1 ("Bad" figure):** Tangled 6+ line spaghetti chart, tiny unreadable tick labels, rainbow color scale, or red-green-only encoding that fails color-blind viewers (src-065, src-064).
- **P2 (Unadapted paper figure on slides):** Copy-pasting a dense journal PDF figure straight onto a slide with 7-point axis labels instead of enlarging type and simplifying panels for projection (src-065).
- **P3 ("Ugly" polish):** Minor spacing, alignment, or font inconsistencies on an otherwise clear and honest chart—fix only after P0–P2 issues are resolved (src-065).

## Related

- [[Graphical Perception and Chart Choice]]
- [[Data-Ink, Chartjunk, and Graphical Integrity]]
- [[Small Multiples, Sparklines, and High-Resolution Evidence]]
- [[Alberto Cairo - The Functional Art, The Truthful Art, and How Charts Lie]]
- [[Colin Ware - Information Visualization Perception for Design]]
- [[Tamara Munzner - Visualization Analysis and Design]]
- [[Accessible Presentations]]
- [[Typography, Color, and Layout for Projection]]
- [[Visual and Data-Graphic Review Flow]]
