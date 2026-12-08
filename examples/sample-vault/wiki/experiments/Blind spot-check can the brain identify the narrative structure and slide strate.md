---
type: "experiment"
title: "Blind spot-check can the brain identify the narrative structure and slide strate"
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
  - "[[Narrative Structure Sparkline, Contrast, and the Arc]]"
  - "[[Ballroom, Conference Room, and Handout Slide Density by Forum]]"
  - "[[Presentation Modes Persuade, Read, Experience]]"
  - "[[What do Rosling, Lessig, Urban, Meeker, Victor, and Duarte do with slides that a]]"
  - "[[impeccable Design Skill v4.13.2 - Critique Method and Rubric]]"
  - "[[Presentation Critique Flow (intake to story scoring to slide heuristics to prior]]"
  - "[[Uncertainty Eval Policy]]"
  - "[[Claim Verification Flow]]"
  - "[[Assertion-Evidence Slides]]"
  - "[[Rapid-Fire Visual Rhythm (Lessig Method)]]"
source_urls:
  - "https://www.wiley.com/en-us/shop/general-introductory-business-management/resonate-present-visual-stories-that-transform-audiences-p-9780470632017"
  - "https://www.pearson.com/en-gb/subject-catalog/p/the-pyramid-principle/P200000015259/9781292763255"
  - "https://www.wiley.com/en-us/shop/general-introductory-business-management/advanced-presentations-by-design-creating-communication-that-drives-action-2nd-edition-p-9781118347911"
  - "https://www.ijee.ie/articles/Vol29-6/23_ijee2791ns.pdf"
  - "https://www.edwardtufte.com/notebook/powerpoint-does-rocket-science-and-better-techniques-for-technical-reports/"
  - "https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/skill/SKILL.src.md"
  - "https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/skill/reference/critique.md"
  - "https://www.ted.com/talks/hans_rosling_global_population_growth_box_by_box"
  - "https://www.ted.com/talks/lawrence_lessig_laws_that_choke_creativity"
  - "https://www.ted.com/talks/tim_urban_inside_the_mind_of_a_master_procrastinator"
  - "https://archive.org/details/mw2007_iphone1000_100.1"
  - "https://vimeo.com/906418692"
  - "https://www.bondcap.com/reports/it19/"
---
# Blind Spot-Check: Can the Brain Identify the Narrative Structure and Slide Strategy of an Unfamiliar Talk?

Confidence tag: practitioner. This falsifiable experiment tests whether the brain genuinely diagnoses narrative architecture and slide-as-prop strategy from raw talk artifacts rather than pattern-matching famous speaker names from memory. The blind-evaluation design borrows impeccable's rule against anchoring bias (practitioner; src-072a).

## Hypothesis

Given an anonymized transcript excerpt and slide-behavior summary (with speaker name, title, venue, and brand identifiers stripped) from an unfamiliar or held-out talk, the brain—guided by its vault concepts and [[Presentation Critique Flow (intake to story scoring to slide heuristics to prior|Presentation Critique Flow]]—will accurately classify:
1. The primary narrative structure (contrast sparkline per src-001, answer-first SCQ pyramid per src-009, live-demo thesis escalation per src-105, personal story arc, or rapid synthesis).
2. The slide/prop strategy and forum fit (no-slides, physical props as in src-039, rapid-fire Lessig cadence as in src-041a, minimalist keynote anchors as in src-083 and src-085, assertion-evidence as in src-014b, or dense reference synthesis as in src-107).
3. The closest impeccable surface mode—Persuade, Read, or Experience (practitioner; src-028)—and the governing boundary condition where that strategy would break.

## Method

1. **Assemble a 6-talk blind evaluation pack.** Select six talks spanning distinct narrative and slide regimes—at least three held-out talks not indexed in `references/source-ledger.json` plus three anonymized controls modeled on distinct regimes (for example, physical-prop narration like src-039, minimalist visual-character comedy like src-083, live interactive demo like src-105, high-density analytical synthesis like src-107, rapid-fire visual punctuation like src-041a, or assertion-evidence technical teaching per src-014b).
2. **Strip identifying metadata before presentation.** Remove speaker names, conference brands, talk titles, and famous catchphrases from the test packet. Provide only: (a) a structural transcript excerpt (opening, midpoint pivot, and close), (b) a factual slide/prop log (slide count, median on-screen words per slide, visual types, demo or prop beats), and (c) forum context (room type, audience, and slot length).
3. **Establish an independent reference key.** Before running the brain, two reviewers independently label each talk's narrative structure, forum-matched slide density (src-012, src-022b), surface mode (src-028), and primary failure risk if transferred to a mismatched forum, resolving disagreements before scoring.
4. **Run the brain in a fresh session with no leakage.** Invoke the brain on each anonymized packet using [[Presentation Critique Flow (intake to story scoring to slide heuristics to prior|Presentation Critique Flow]] (and `scripts/import_deck.py` plus `scripts/score_critique.py` where a Markdown deck export is provided). Require the brain to output: (a) classified narrative structure with cited ledger IDs, (b) classified slide/prop strategy and mode, (c) two concrete moves worth borrowing, and (d) one forum where the same slide strategy would fail.
5. **Score blindly against the reference key.** Grade agreement on structure, slide strategy, mode mapping, and citation accuracy without knowing whether an item was a held-out talk or an anonymized control.

## Measures

- **Narrative structure classification accuracy:** exact or primary-family match against the reference key (0-6).
- **Slide/prop strategy and density classification accuracy:** correct placement on the forum-density spectrum from [[Ballroom, Conference Room, and Handout Slide Density by Forum]] (0-6).
- **Mode and boundary-condition fidelity:** whether the brain assigns the right Persuade/Read/Experience mode (src-028) and names a valid failure forum rather than issuing a blanket rule like "never use text" (0-6).
- **Citation discipline:** percentage of domain claims citing valid ledger IDs with accurate confidence tags (`evidence-based`, `practitioner`, `contested`, `folklore`) and zero fabricated facts.
- **Name-guessing leakage rate:** count of cases where the brain guessed the speaker's identity and relied on unprovided biographical details instead of the supplied artifact.

## Success threshold

- Narrative structure accuracy >= 5/6 (at least 2/3 on the held-out talks).
- Slide/prop strategy and forum-density accuracy >= 5/6.
- Mode and boundary-condition accuracy >= 5/6, with zero universal "one-size-fits-all" slide bans.
- 100% valid ledger citations and zero fabricated statistics or quotes.
- Zero ungrounded biographical extrapolations on anonymized packets.

## Risks and confounds

- **Memorization leakage:** Even with names removed, famous metaphors or distinctive slide counts (such as 333 dense slides echoing src-107 or a three-in-one reveal echoing src-085) can trigger recall of training data rather than true structural diagnosis. Mitigation: weight the pass/fail gate heavily on the three newly selected, lower-profile held-out talks.
- **Hybrid talks:** Real talks frequently blend structures (for example, an answer-first opening followed by a sparkline contrast body). Mitigation: allow primary + secondary structure labels in the rubric and score on structural reasoning rather than single-word taxonomy trivia.
- **Transcript-only blindness:** Stripping video removes vocal cadence, comedic timing, and stage movement; the slide/prop log must faithfully note prop beats and pauses so the test measures analytical skill rather than missing input.

## Sources

- `src-001` (Duarte sparkline and contrast arc; practitioner)
- `src-009` (Minto Pyramid Principle and SCQ structure; practitioner)
- `src-012` (Abela forum-dependent slide density; practitioner)
- `src-014b` (Garner & Alley assertion-evidence structure; evidence-based)
- `src-022b` (Tufte handout-first high-density boundary; contested)
- `src-028` (impeccable Persuade, Read, Experience modes; practitioner)
- `src-072a` (impeccable blind independent review to prevent anchoring bias; practitioner)
- `src-039`, `src-041a`, `src-083`, `src-085`, `src-105`, `src-107` (reference exemplar strategies spanning props, rapid-fire slides, minimalist narrative, theatrical demo, live prototype, and high-density synthesis; practitioner / contested)

## Related

- [[Narrative Structure Sparkline, Contrast, and the Arc]]
- [[Ballroom, Conference Room, and Handout Slide Density by Forum]]
- [[Presentation Modes Persuade, Read, Experience]]
- [[What do Rosling, Lessig, Urban, Meeker, Victor, and Duarte do with slides that a]]
- [[impeccable Design Skill v4.13.2 - Critique Method and Rubric]]
- [[Presentation Critique Flow (intake to story scoring to slide heuristics to prior]]
- [[Uncertainty Eval Policy]]
- [[Claim Verification Flow]]
- [[Assertion-Evidence Slides]]
- [[Rapid-Fire Visual Rhythm (Lessig Method)]]
