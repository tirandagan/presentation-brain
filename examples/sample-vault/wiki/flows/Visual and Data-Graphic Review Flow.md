---
type: "flow"
title: "Visual and Data-Graphic Review Flow"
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
  - "[[Presentation Critique Flow (intake to story scoring to slide heuristics to prior]]"
  - "[[Data-Ink, Chartjunk, and Graphical Integrity]]"
  - "[[Graphical Perception and Chart Choice]]"
  - "[[Data as Story Context, Focus, and the One-Point Chart]]"
  - "[[The Chartjunk Debate Embellishment and Memorability]]"
  - "[[Visual Hierarchy, Gestalt, and Scanning]]"
  - "[[Design Restraint and Anti-Slop]]"
  - "[[Typography, Color, and Layout for Projection]]"
  - "[[Usability Heuristics for Slides]]"
  - "[[Accessible Presentations]]"
  - "[[Small Multiples, Sparklines, and High-Resolution Evidence]]"
  - "[[Alberto Cairo - The Functional Art, The Truthful Art, and How Charts Lie]]"
source_urls:
  - "https://www.edwardtufte.com/book/the-visual-display-of-quantitative-information/"
  - "https://www.edwardtufte.com/book/beautiful-evidence/"
  - "https://doi.org/10.1080/01621459.1984.10478080"
  - "https://idl.uw.edu/papers/crowdsourcing-graphical-perception"
  - "https://shop.elsevier.com/books/information-visualization/ware/978-0-12-812875-6"
  - "https://wwnorton.com/books/9781324001560"
  - "https://www.wiley.com/en-us/shop/general-introductory-mathematics/storytelling-with-data-a-data-visualization-guide-for-business-professionals-p-9781119002253"
  - "https://doi.org/10.1145/1753326.1753716"
  - "https://doi.org/10.1109/TVCG.2013.234"
  - "https://www.nngroup.com/articles/visual-hierarchy-ux-definition/"
  - "https://www.nngroup.com/articles/gestalt-proximity/"
  - "https://www.nngroup.com/articles/gestalt-similarity/"
  - "https://www.nngroup.com/articles/ten-usability-heuristics/"
  - "https://www.nngroup.com/articles/dashboards-preattentive/"
  - "https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/skill/reference/craft-floor.md"
  - "https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/skill/reference/distill.md"
  - "https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/skill/reference/critique.md"
  - "https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/skill/reference/critique-rubric.md"
  - "https://www.w3.org/WAI/teach-advocate/accessible-presentations/"
  - "https://www.w3.org/TR/WCAG22/"
  - "https://support.microsoft.com/en-us/accessibility/powerpoint/make-your-powerpoint-presentations-accessible-to-people-with-disabilities"
  - "https://doi.org/10.1007/s10648-020-09522-4"
---
# Visual and Data-Graphic Review Flow

Confidence tag: practitioner. This flow audits slide layouts, visual hierarchy, charts, and accessibility either as Step 4 of [[Presentation Critique Flow (intake to story scoring to slide heuristics to prior|Presentation Critique Flow]] or as a standalone pre-ship check for data-heavy presentations. It unites graphical perception science (src-019a, src-019b, src-064), information design (src-017, src-061c, src-020), usability and Gestalt research (src-023a, src-023b, src-023c, src-024, src-069b), impeccable craft restraint (src-027a, src-027b, src-072a, src-072b), W3C WAI accessible-presentation guidance (src-029a), and WCAG 2.2 accessibility standards (src-029b).

## Trigger

Run this flow whenever a deck contains charts, tables, diagrams, screenshots, or complex multi-element slide layouts, or when a speaker asks why slides feel cluttered, hard to scan, or untrustworthy.

## Inputs

- Normalized presentation JSON from `scripts/import_deck.py --deck <deck> --out presentation.json` plus exported visual renders of the slides for human or visual-agent inspection.
- Presentation brief specifying forum (keynote, technical, decision, pre-read, or ceremonial), viewing environment (ballroom projector, conference room screen, remote laptop, or printed handout), and target audience.
- Underlying chart source data or notes needed to verify headlines against plotted values.

## Steps

1. **Keep holistic visual judgment isolated from deterministic mechanical checks.** Following impeccable's critique invariant, record holistic visual impressions before reading mechanical detector logs when doing a full design review so automated flags do not anchor judgment (practitioner; src-072a). Run `scripts/score_critique.py --presentation presentation.json --brief brief.json` to collect deterministic flags on forum slide density, chunking (more than 4 items per group, anchored to Cowan's working-memory limit; practitioner/evidence-based, src-072b), missing slide titles, and missing or filename-only alt text (practitioner; src-056).
2. **Audit graphical integrity on every chart (P0 gate).** Verify that visual proportions match numerical quantities with a Lie Factor near 1 and honest baselines (practitioner; src-017, [[Data-Ink, Chartjunk, and Graphical Integrity]]). Screen every chart against Alberto Cairo's five distortion modes: poor design, dubious data, insufficient context, concealed uncertainty, and suggestive patterns unsupported by evidence (practitioner; src-061c, [[Alberto Cairo - The Functional Art, The Truthful Art, and How Charts Lie]]). Confirm that the slide headline and spoken claim match what the plotted data actually show; any misleading scale or distorted comparison is a P0 blocker.
3. **Evaluate visual encoding accuracy against graphical perception.** Check whether each quantitative chart uses high-accuracy encodings—aligned position on a common scale or bar length—rather than lower-accuracy area, angle, or circular comparisons like pie charts or treemaps when precise comparison matters (evidence-based; src-019a, src-019b, src-069b, [[Graphical Perception and Chart Choice]]). For multi-series comparisons, test whether small multiples or inline sparklines reduce clutter compared with spaghetti charts (practitioner; src-021, [[Small Multiples, Sparklines, and High-Resolution Evidence]]).
4. **Separate exploratory clutter from explanatory focus.** Apply Cole Nussbaumer Knaflic's explanatory lens: strip non-essential gridlines, heavy borders, and separated legends, push context series into neutral gray, and reserve one strategic accent color with direct on-chart labels and an action title stating the takeaway (practitioner; src-020, [[Data as Story Context, Focus, and the One-Point Chart]]). Apply Nielsen's "recognition rather than recall" heuristic so viewers never hunt back and forth between a legend and a curve (evidence-based; src-024).
5. **Check embellishment and decorative media against boundary conditions.** Strip gratuitous clip art, stock decorations, and irrelevant visual trivia—seductive details produce a statistically significant negative effect on learning and retention (evidence-based; src-015d). However, do not enforce rigid minimalism blindly: a small controlled study found that visual embellishments did not degrade immediate comprehension and improved 2-3 week recall (evidence-based; src-018a), and a large-scale memorability study found that recognizable pictorial objects make charts more memorable (evidence-based; src-018b, [[The Chartjunk Debate Embellishment and Memorability]]). Keep domain-relevant visual anchors in Persuade/keynote forums while maximizing clean data-ink in analytical decision decks.
6. **Verify visual hierarchy, Gestalt grouping, and anti-slop craft floors.** Inspect each slide for one clear entry point established through scale, luminance contrast, and spatial grouping (practitioner; src-023a; evidence-based; src-064, [[Visual Hierarchy, Gestalt, and Scanning]]). Replace unnecessary card boxes and nested containers with whitespace proximity (evidence-based; src-023b; practitioner; src-027b) and reserve shared color/shape similarity strictly for related items (evidence-based; src-023c). Limit palettes to neutrals plus 1-2 intentional accents, hold typography to one family with clear size/weight steps, and reject generic AI/template defaults such as redundant card grids, decorative glass/blur, gradient text, or emoji replacing real icons (practitioner; src-027a, src-027b, [[Design Restraint and Anti-Slop]]).
7. **Check projection and accessibility compliance.** Verify WCAG 2.2 Level AA contrast: at least 4.5:1 for normal text, 3:1 for large text (SC 1.4.3), and 3:1 for meaningful chart marks and icons against adjacent colors (SC 1.4.11), and confirm color is never the sole carrier of meaning (evidence-based standards; src-029b, [[Typography, Color, and Layout for Projection]]). Confirm every meaningful image and chart has alt text, reading order is verified, and speaker notes remind the presenter to verbalize visual takeaways aloud without "as you can see" (evidence-based; src-029a; practitioner; src-056, [[Accessible Presentations]]).
8. **Log numbered findings and render the audit.** Record every visual defect individually as `F1..Fn` with P0-P3 severity, slide number, root cause, concrete fix, and ledger source IDs (practitioner; src-072a), and render the final Markdown report with `scripts/render_critique_report.py --critique critique.json`.

## Outputs

- Slide-by-slide Visual Design and Data-Graphic Audit with numbered `F1..Fn` findings, severities (P0-P3), and concrete redesign moves.
- Chart Integrity Checklist verifying honest scales, encoding choices, direct labeling, and headline-to-data fidelity.
- Accessibility verification list covering WCAG 2.2 contrast, color-independent encoding, alt text, and verbalization cues.

## Guardrails

- **Boundary condition:** Visual polish never rescues a broken story spine—always run story review before pixel polish (see [[Presentation Critique Flow (intake to story scoring to slide heuristics to prior|Presentation Critique Flow]]). Likewise, high-density reference handouts (such as printed 11x17 briefs) follow handout reading rules rather than ballroom word-count caps.
- Do not invent missing data, alter underlying numbers, or smooth away uncertainty to make a chart look cleaner (src-061c).
- When citing impeccable rules (src-027a, src-027b, src-072a, src-072b), note that they originate in web/app UI and apply to slides with projection-distance and viewing-time adjustments.
- Advisory only: output annotated recommendations and mock descriptions rather than mutating original `.pptx` files in place.

## Related

- [[Presentation Critique Flow (intake to story scoring to slide heuristics to prior]]
- [[Data-Ink, Chartjunk, and Graphical Integrity]]
- [[Graphical Perception and Chart Choice]]
- [[Data as Story Context, Focus, and the One-Point Chart]]
- [[The Chartjunk Debate Embellishment and Memorability]]
- [[Visual Hierarchy, Gestalt, and Scanning]]
- [[Design Restraint and Anti-Slop]]
- [[Typography, Color, and Layout for Projection]]
- [[Usability Heuristics for Slides]]
- [[Accessible Presentations]]
- [[Small Multiples, Sparklines, and High-Resolution Evidence]]
- [[Alberto Cairo - The Functional Art, The Truthful Art, and How Charts Lie]]
