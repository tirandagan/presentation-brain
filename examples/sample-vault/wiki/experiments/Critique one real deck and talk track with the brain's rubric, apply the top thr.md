---
type: "experiment"
title: "Critique one real deck and talk track with the brain's rubric, apply the top thr"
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
  - "[[Presentation Critique Flow (intake to story scoring to slide heuristics to prior]]"
  - "[[Usability Heuristics for Slides]]"
  - "[[Cognitive Load and Chunking]]"
  - "[[Time Budgets, Speaking Rate, and Constrained Formats]]"
  - "[[Cutting a Talk When Time Is Slashed]]"
  - "[[Visual and Data-Graphic Review Flow]]"
  - "[[impeccable Design Skill v4.13.2 - Critique Method and Rubric]]"
  - "[[Controlled evidence on minimalist vs text-rich slides for live business audience]]"
  - "[[impeccable targets web and app UI; slide-specific transfer of its rules needs bo]]"
  - "[[Uncertainty Eval Policy]]"
source_urls:
  - "https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/skill/reference/critique.md"
  - "https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/skill/reference/critique-rubric.md"
  - "https://www.nngroup.com/articles/ten-usability-heuristics/"
  - "https://www.ijee.ie/articles/Vol29-6/23_ijee2791ns.pdf"
  - "https://doi.org/10.1016/j.compedu.2012.01.013"
  - "https://doi.org/10.1007/s10648-020-09522-4"
  - "https://www.isca-archive.org/interspeech_2006/yuan06_interspeech.html"
  - "https://www.mheducation.com/highered/product/the-art-of-public-speaking-lucas.html"
  - "https://ocw.mit.edu/courses/res-tll-005-how-to-speak-january-iap-2018/"
  - "https://www.w3.org/WAI/teach-advocate/accessible-presentations/"
  - "https://www.edwardtufte.com/book/the-visual-display-of-quantitative-information/"
  - "https://wwnorton.com/books/9781324001560"
---
# Critique One Real Deck and Talk Track With the Brain's Rubric, Apply the Top Three Fixes, and Measure Before/After Improvement

Confidence tag: practitioner. This falsifiable field experiment tests the core promise of [[Presentation Critique Flow (intake to story scoring to slide heuristics to prior|Presentation Critique Flow]]: that running the brain's story-first rubric and applying only its top three P0/P1 findings produces measurable gains in audience comprehension, time fit, and perceived clarity—not just cosmetic polish.

## Hypothesis

When a real, unedited 10-to-20-minute presentation (deck plus talk track) is audited with the brain's full critique pipeline (`scripts/import_deck.py`, `scripts/score_critique.py`, `scripts/render_critique_report.py`, plus story and heuristic judgment per src-072a and src-072b), applying only the top three prioritized findings (story and time-fit fixes outranking visual polish) will:
1. Eliminate all P0 blockers (such as a talk track running more than 10% over the slot, the P0 threshold `scripts/score_critique.py` applies at a 120-150 WPM planning pace per src-036e, or misleading charts per src-017 and src-061c).
2. Measurably improve blind-evaluator comprehension and clarity scores compared with the original version, consistent with controlled evidence on reducing speech-suppressing text (src-015b), removing seductive details (src-015d), and strengthening slide structure (src-014b).
3. Achieve a higher perceived clarity-per-hour-of-editing ratio than a visual-only cleanup pass.

## Method

1. **Select one authentic baseline presentation.** Choose a real, non-confidential talk and deck (10-20 minutes) with a written talk track or complete speaker notes and a concrete brief (audience, forum, time allotted, goal, and Q&A buffer). Preserve the untouched baseline copy as Version A.
2. **Run the deterministic critique pipeline.** Normalize Version A with `scripts/import_deck.py --deck baseline.pptx --talk-track baseline.md --out baseline.json`, run `scripts/score_critique.py --presentation baseline.json --brief brief.json --out critique.json`, and render the Markdown report with `scripts/render_critique_report.py --critique critique.json`.
3. **Complete the independent judgment review.** Following src-072a, score the five story dimensions (0-4 each, 20 max: big idea, forum-matched structure, empowerment-promise opening per src-035, contribution close per src-035, and talk-track flow) before scoring Nielsen's ten adapted slide heuristics (0-4 each, 40 max; src-024, src-072b), cognitive-load chunking (<=4 items per group; src-072b), accessibility (src-029a), and 2-3 audience personas.
4. **Apply strictly the top three P0/P1 findings to create Version B.** Restrict revisions to the top three findings ranked by severity (story and time-fit before visual tweaks). Record editing time spent and keep core facts, evidence, and speaker identity constant.
5. **Re-run the automated checks and blind audience evaluation.** Run `scripts/import_deck.py` and `scripts/score_critique.py` on Version B to log mechanical delta (word-budget overrun, section split against src-030's 10-20% / 70-85% / 5-10% targets, dense-slide count, chunking failures, alt-text gaps, myth flags). Present Version A and Version B (recorded or read at consistent 130 WPM pacing, order counterbalanced) to 6-12 blind raters representing the target audience, followed by a 5-question comprehension check and a 1-5 clarity/actionability rating.

## Measures

- **Mechanical score delta:** change in P0/P1 finding count, word-budget overrun percentage at 130 WPM (src-036e), dense-slide count, chunking failures (>4 items per group; src-072b), and myth hits.
- **Rubric score delta:** change in story score (out of 20) and adapted Nielsen slide heuristic score (out of 40) scored by a second blind reviewer using [[Usability Heuristics for Slides]] and [[impeccable Design Skill v4.13.2 - Critique Method and Rubric]].
- **Audience comprehension:** percentage of correct answers on 5 factual and takeaway-synthesis questions (modeled on src-014b's comprehension evaluation).
- **Perceived clarity and decision readiness:** blind rater 1-5 ratings on "I understood the main point," "The slides helped rather than distracted," and "I know what action or decision is requested."
- **Edit efficiency:** total minutes required to apply the top three fixes.

## Success threshold

- Version B eliminates 100% of P0 findings and reduces total P0+P1 findings by at least 50%.
- Blind audience comprehension on Version B exceeds Version A by at least +15 percentage points (or reaches >= 85% if baseline is already >= 75%).
- Blind raters prefer Version B on clarity and actionability by at least a 2:1 margin, with mean clarity rating increasing by >= 0.7 points on a 5-point scale.
- Story score improves by at least +4 points (out of 20) without introducing any unverified claim or myth.

## Risks and confounds

- **Small sample variance:** A single deck and 6-12 raters cannot establish universal causal proof across all forums; this probe tests practical rubric utility and helps close [[Controlled evidence on minimalist vs text-rich slides for live business audience]] and [[impeccable targets web and app UI; slide-specific transfer of its rules needs bo|impeccable UI-to-slide transfer]] only incrementally.
- **Order and familiarity bias:** If the same raters see Version A then Version B, learning from Version A inflates Version B comprehension. Mitigation: split raters into two independent groups (between-subjects) for comprehension, or counterbalance order strictly for side-by-side preference ratings.
- **Speaker delivery drift:** Rehearsing Version B could improve vocal confidence independently of the rubric fixes. Mitigation: rehearse both versions equally or deliver from clean timed recordings at matched ~130 WPM pace.
- **Ceiling effect on already-strong decks:** Testing on a polished keynote leaves little room for measurable gain. Mitigation: pick a realistic first-draft internal deck with at least one P0 or two P1 issues.

## Sources

- `src-072a`, `src-072b` (impeccable v4.13.2 critique method, severity ranking, cognitive-load checklist, and 0-4 heuristic rubric; practitioner)
- `src-024` (Nielsen's 10 usability heuristics; evidence-based)
- `src-014b` (Garner & Alley controlled comprehension/recall methodology; evidence-based)
- `src-015b`, `src-015d` (speech suppression by dense text and negative learning effect of seductive details; evidence-based)
- `src-036e` (130 WPM planning pace vs. natural conversation; evidence-based)
- `src-030`, `src-035` (intro/body/close split and empowerment-promise/contribution framing; evidence-based / practitioner)
- `src-017`, `src-061c` (graphical integrity and chart-distortion checks; practitioner)
- `src-029a` (W3C WAI accessible presentation criteria; evidence-based)

## Related

- [[Presentation Critique Flow (intake to story scoring to slide heuristics to prior]]
- [[Usability Heuristics for Slides]]
- [[Cognitive Load and Chunking]]
- [[Time Budgets, Speaking Rate, and Constrained Formats]]
- [[Cutting a Talk When Time Is Slashed]]
- [[Visual and Data-Graphic Review Flow]]
- [[impeccable Design Skill v4.13.2 - Critique Method and Rubric]]
- [[Controlled evidence on minimalist vs text-rich slides for live business audience]]
- [[impeccable targets web and app UI; slide-specific transfer of its rules needs bo]]
- [[Uncertainty Eval Policy]]
