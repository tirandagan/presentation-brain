---
type: "concept"
title: "Design Basics Contrast, Repetition, Alignment, Proximity"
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
  - "[[Typography, Color, and Layout for Projection]]"
  - "[[Visual Hierarchy, Gestalt, and Scanning]]"
  - "[[Design Restraint and Anti-Slop]]"
  - "[[Slides as Props, Not Teleprompters]]"
  - "[[Josef Albers - Interaction of Color]]"
  - "[[Accessible Presentations]]"
  - "[[Ballroom, Conference Room, and Handout Slide Density by Forum]]"
  - "[[Cognitive Load and Chunking]]"
  - "[[Nancy Duarte - slide ology]]"
source_urls:
  - "https://www.peachpit.com/store/non-designers-design-book-the-9780133966152"
  - "https://www.nngroup.com/articles/gestalt-proximity/"
  - "https://www.nngroup.com/articles/gestalt-similarity/"
  - "https://www.nngroup.com/articles/visual-hierarchy-ux-definition/"
  - "https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/skill/SKILL.src.md"
  - "https://www.w3.org/TR/WCAG22/"
---

# Design Basics: Contrast, Repetition, Alignment, Proximity

Confidence tag: practitioner (Robin Williams, *The Non-Designer's Design Book*, 4th ed., 2014/2015, src-025), closely aligned with Gestalt perception and visual hierarchy principles (src-023a, src-023b, src-023c). Four mechanical rules—Contrast, Repetition, Alignment, and Proximity (CRAP)—give non-designers an immediate, auditable checklist to turn messy slides into clean, scannable layouts without custom graphic illustration.

## Core ideas

- **Contrast creates focal hierarchy (practitioner, src-025; src-023a):** If two elements are not meant to be the same, make them decisively different in size, weight, color, or spacing. Timid differences (such as 18pt versus 20pt text, or two similar blues) look like mistakes rather than deliberate emphasis.
- **Repetition builds deck-wide cohesion (practitioner, src-025; src-023c):** Reusing consistent typography, accent colors, icon styles, and title positions across slides tells the audience how the deck is structured so they never have to relearn the layout on every click.
- **Alignment eliminates visual drift (practitioner, src-025):** Every element on a slide should share a deliberate horizontal or vertical edge with another element. Arbitrary placement and mixed center-plus-left alignment create visual friction and weaken authority.
- **Proximity encodes conceptual grouping (practitioner, src-025; src-023b):** Items that belong together should sit closer to each other than to unrelated items. Whitespace replaces heavy boxes and dividing lines as the cleanest way to group information.
- **Type contrast without clutter (practitioner, src-025):** Pairing distinct typographic roles (for instance, bold display headlines with clean neutral labels) establishes reading order faster than decorative boxes or drop shadows.

## How to apply it

1. **Apply Proximity before drawing boxes.** Delete unnecessary borders, shaded cards, and gridlines; group related callouts, numbers, and captions by tightening internal spacing and widening gaps between separate ideas (src-025, src-023b).
2. **Snap every slide to one strong alignment axis.** Favor crisp left alignment for body copy, headlines, and multi-line labels rather than weak centered stacks; check that titles stay anchored to identical coordinates across consecutive slides (src-025).
3. **Push Contrast decisively on the one thing that matters.** Make the primary statistic, takeaway headline, or highlighted data series dramatically larger, bolder, or higher-contrast than supporting context—and verify legibility against WCAG contrast baselines (src-025, src-029b).
4. **Lock Repetition in the slide master.** Standardize one primary typeface (or at most two contrasting roles), a restrained palette of neutrals plus 1–2 intentional colors, consistent chart labeling, and uniform margins across the entire deck (src-025, src-027b).
5. **Run a three-second squint test.** Blur your eyes at each slide: you should immediately see one clear entry point (Contrast), cleanly grouped clusters (Proximity), straight visual edges (Alignment), and recognizable family resemblance to neighboring slides (Repetition).

## By forum and style

- **Minimalist keynotes (minimalist):** Contrast and Alignment carry the entire slide—a single bold statement or high-impact image needs decisive scale contrast and disciplined placement to feel intentional ([[Slides as Props, Not Teleprompters]]).
- **Content-rich executive and consulting decks (content-rich / consulting):** Proximity and Repetition do the heavy lifting, allowing multi-panel analytical slides to scan cleanly without collapsing into boxed clutter ([[Ballroom, Conference Room, and Handout Slide Density by Forum]]).
- **Technical and assertion-evidence talks (technical):** Consistent Alignment keeps assertion headlines anchored while Contrast highlights the single focal region of a diagram or plot ([[Assertion-Evidence Slides]]).
- **Pre-reads and handouts (read mode):** CRAP directly governs print-derived document layout—where Williams's original examples live—making multi-page handouts effortless to skim (src-025).
- **Ceremonial talks (no-slides):** Not applicable to slide design.

## Boundary conditions and critiques

- **Print-design origin (practitioner caveat, src-025):** Williams's textbook teaches flyers, newsletters, and print layouts rather than projected presentations; it does not address narrative structure, talk-track pacing, cognitive load in live speech, or viewing-distance scaling.
- **Mechanical polish cannot rescue weak content:** A deck with flawless CRAP alignment still fails if the story spine is missing, the slide duplicates spoken prose, or the visual evidence is irrelevant ([[What Slide Research Shows Bullets and Seductive Details]]).
- **Repetition can turn monotonous (practitioner judgment):** Rigidly repeating identical layouts across a long run of slides can flatten attention; a deliberate structural break at chapter turns restores emphasis, in the spirit of committing to one decisive move in otherwise flat sections (src-027d).
- **Contrast alone is not accessibility:** High aesthetic contrast can still fail color-vision-deficiency checks or WCAG 2.2 contrast ratios if hue replaces luminance difference ([[Accessible Presentations]], src-029b).

## Use in critiques

- **P1 — No clear focal point (failed Contrast):** Flag slides where headline, body text, labels, and charts compete at nearly equal visual weight (src-025, src-023a). Identify the primary takeaway and amplify its scale or contrast.
- **P2 — Boxed clutter instead of Proximity:** Flag slides wrapped in repetitive rounded cards, borders, or heavy lines when whitespace grouping would clarify structure cleanly (src-025, src-023b, src-027a, src-027b).
- **P2 — Drifting titles and broken Alignment:** Flag titles, margins, or columns that jump pixel positions from slide to slide, or mix centered headings with left-aligned body blocks arbitrarily (src-025).
- **P2 — Visual incoherence (broken Repetition):** Flag decks mixing three or more font families, mismatched icon stroke weights, or inconsistent color meanings across slides (src-025, src-023c).
- **P3 — Timid typographic hierarchy:** Flag subheads and labels differing by only 1–2 points from surrounding text; widen the scale step decisively (src-025).

## Related

- [[Typography, Color, and Layout for Projection]]
- [[Visual Hierarchy, Gestalt, and Scanning]]
- [[Design Restraint and Anti-Slop]]
- [[Slides as Props, Not Teleprompters]]
- [[Josef Albers - Interaction of Color]]
- [[Accessible Presentations]]
- [[Ballroom, Conference Room, and Handout Slide Density by Forum]]
- [[Cognitive Load and Chunking]]
- [[Nancy Duarte - slide ology]]
- [[impeccable Design Skill v4.13.2 - Critique Method and Rubric]]
