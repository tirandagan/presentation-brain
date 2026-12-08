---
type: "concept"
title: "Kurt Vonnegut - Shapes of Stories and Reagan et al. Emotional Arcs (EPJ Data Sci"
domain: "Storytelling-first presentation craft: narrative structure, talk-track writing, speaker delivery, and slides used as props, learned from the world's best TED, keynote, academic, and technical speakers (weighted toward those who use slides masterfully), adaptable from minimalist one-image slides to content-rich decks carried by a strong talk track, tuned to audience, forum, and time allotted, and grounded in rhetoric, narrative research, information design (Tufte), usability research (Nielsen Norman Group), impeccable's design principles, and delivery science"
status: "active"
created: "2026-05-16"
updated: "2026-05-16"
tags:
  - "domain/storytelling-first-presentation-craft-narrative-structure-talk-t"
  - "type/concept"
  - "confidence/evidence-based"
confidence: "evidence-based"
related:
  - "[[Narrative Structure Sparkline, Contrast, and the Arc]]"
  - "[[Robert McKee - Story and Storynomics]]"
  - "[[Personal Story Craft Stakes and the Five-Second Moment]]"
  - "[[Why Stories Persuade Narrative Transportation]]"
  - "[[Rhetorical Foundations Ethos, Pathos, Logos, and Genre]]"
  - "[[Answer-First Structure for Decision Forums]]"
  - "[[Time Budgets, Speaking Rate, and Constrained Formats]]"
  - "[[Audience, Forum, and Time Fit]]"
  - "[[Presentation Critique Flow (intake to story scoring to slide heuristics to prior]]"
source_urls:
  - "https://www.sevenstories.com/books/4743-a-man-without-a-country"
  - "https://doi.org/10.1140/epjds/s13688-016-0093-1"
  - "https://www.ted.com/talks/nancy_duarte_the_secret_structure_of_great_talks"
  - "https://mckeestory.com/books/story"
---

# Kurt Vonnegut: Shapes of Stories and Reagan et al. Emotional Arcs (EPJ Data Science 2016)

Confidence tag: evidence-based for the computational corpus analysis of emotional arcs in fiction (src-048b); practitioner for transferring those narrative shapes to live presentations (src-048a). Kurt Vonnegut proposed in his "Shapes of Stories" lecture and *A Man Without a Country* that narratives can be plotted on an ill-fortune-to-good-fortune axis over time (src-048a). In 2016, Andrew Reagan and colleagues empirically tested that intuition across 1,327 English-language novels in *EPJ Data Science*, finding that story sentiment trajectories cluster around six basic shapes (src-048b).

## Core ideas

- **Plotting fortune over time reveals narrative contour (practitioner):** Vonnegut sketched stories along two axes—Beginning-to-End horizontally and Ill Fortune-to-Good Fortune vertically—illustrating classic contours such as "Man in a Hole" (someone gets into trouble, then climbs out better than before) and "Cinderella" (rise, sudden plunge, final triumph) (src-048a).
- **Six empirically dominant emotional arcs in fiction (evidence-based):** Reagan et al. (2016) applied computational sentiment analysis (hedonometer scoring and singular value decomposition/clustering) to 1,327 Project Gutenberg novels and identified six core building-block emotional arcs (src-048b):
  1. **Rags to Riches** (steady rise)
  2. **Tragedy / Riches to Rags** (steady fall)
  3. **Man in a Hole** (fall then rise)
  4. **Icarus** (rise then fall)
  5. **Cinderella** (rise, fall, rise)
  6. **Oedipus** (fall, rise, fall)
- **Shifting and compound trajectories are among the most popular (evidence-based):** In Reagan et al.'s corpus, the arcs associated with the most downloads included shifting and compound shapes such as Icarus, Oedipus, and two sequential Man-in-a-Hole arcs (src-048b).
- **Structural kinship with presentation pacing tools (practitioner):** Plotting a talk's emotional and fortune contour across allotted time reinforces Duarte's sparkline diagnostic (src-002) and McKee's value-charge turns (src-044a): monotonic presentations lose attention because nothing rises, falls, or resolves.

## How to apply it

1. **Sketch your talk's fortune curve against the clock before finalizing slides.** Plot your audience's or protagonist's perceived fortune across the timeline of your slot; if the line is flat from minute 0 to minute 20, the talk lacks genuine tension or progression (src-048a, src-002).
2. **Use "Man in a Hole" for problem-solving and turnaround talks.** Open in recognizable stability, descend honestly into the real failure, bottleneck, or crisis, and climb out through the insight or solution that leaves the team stronger (src-048a, src-048b).
3. **Use "Icarus" or "Tragedy" deliberately for cautionary briefings.** As a practitioner adaptation rather than a finding of the fiction-corpus study, incident postmortems, risk warnings, and security talks can trace an early apparent win (rise) colliding with an unseen flaw (fall), ending with the concrete safeguard needed to prevent recurrence (src-048a, src-048b).
4. **Use "Cinderella" (rise-fall-rise) for longer keynotes.** As a practitioner heuristic (the corpus study did not test talk length or pacing), a longer talk can layer an early win, a deeper complication, and a hard-won breakthrough instead of stretching a single Man-in-a-Hole turn (src-048a, src-048b). See [[Time Budgets, Speaking Rate, and Constrained Formats]].
5. **Align visual pacing with the contour.** Keep slide rhythm restrained during descent/tension beats and reserve visual clarity and release for the upward turn so the screen tracks the talk's emotional shape.

## By forum and style

- **Keynotes, TED-style talks, and launch stories:** Strongest fit for intentional emotional pacing—choosing Man in a Hole or Cinderella consciously rather than drifting into an unshaped topic list (src-048a, src-048b).
- **Postmortems, risk reviews, and cautionary talks:** Icarus (early optimism -> overlooked failure -> hard lesson) fits naturally without sensationalism (src-048b).
- **Executive decision meetings and board reviews:** Do not hide a recommendation behind a prolonged suspense curve; deliver the governing answer first via [[Answer-First Structure for Decision Forums]], then use a compact Man-in-a-Hole micro-arc inside a supporting case study if needed.
- **Minimalist vs. content-rich styles:** Contour lives in the sequence of insights and spoken tension, not slide density—even a content-rich analytical presentation feels sharper when its charts trace a clear progression from baseline through anomaly to resolution.

## Boundary conditions and critiques

- **19th-century novel corpus, not live talks:** Reagan et al. (2016) analyzed 1,327 English-language Project Gutenberg books, not spoken business presentations, technical briefings, or slide-supported keynotes (src-048b). Treating the six shapes as direct experimental proof for live decks overclaims the study's scope.
- **Lexical sentiment limitations:** Bag-of-words sentiment scoring measures surface word happiness and misses irony, dry humor, deadpan delivery, and subtext—all major tools for live speakers (src-048b).
- **Not every presentation needs a dramatic plunge:** Routine operational updates, reference walkthroughs, and neutral training modules suffer when speakers manufacture artificial dips just to mimic a "Cinderella" curve.

## Use in critiques

- **P2 — Flat monotonic trajectory in a keynote or story talk:** Flag narrative or persuasive talks whose emotional/fortune line never shifts polarity across the entire runtime (src-048a, src-048b, src-002).
- **P2 — Unintended "Icarus" ending in a persuasive pitch:** Flag launch or strategy decks that peak in the middle and end on unresolved caveats, logistical trivia, or a downward slope when the goal was to inspire action (src-048b).
- **P2 — Overclaiming corpus findings as slide science:** Flag talk tracks or coaching advice that cite Reagan et al. (2016) as proof that all business decks must follow one of six formulas without noting its fiction-corpus boundary (src-048b).

## Related

- [[Narrative Structure Sparkline, Contrast, and the Arc]]
- [[Robert McKee - Story and Storynomics]]
- [[Personal Story Craft Stakes and the Five-Second Moment]]
- [[Why Stories Persuade Narrative Transportation]]
- [[Rhetorical Foundations Ethos, Pathos, Logos, and Genre]]
- [[Answer-First Structure for Decision Forums]]
- [[Time Budgets, Speaking Rate, and Constrained Formats]]
- [[Audience, Forum, and Time Fit]]
- [[Presentation Critique Flow (intake to story scoring to slide heuristics to prior|Presentation Critique Flow]]
