---
type: "concept"
title: "impeccable Design Skill v4.13.2 - Critique Method and Rubric"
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
  - "[[Design Restraint and Anti-Slop]]"
  - "[[Presentation Modes Persuade, Read, Experience]]"
  - "[[impeccable targets web and app UI; slide-specific transfer of its rules needs bo]]"
  - "[[Usability Heuristics for Slides]]"
  - "[[Nielsen Norman Group - Cognitive Load, Chunking, and Progressive Disclosure]]"
  - "[[Cognitive Load and Chunking]]"
  - "[[Presentation Critique Flow (intake to story scoring to slide heuristics to prior]]"
  - "[[Visual and Data-Graphic Review Flow]]"
  - "[[Audience, Forum, and Time Fit]]"
source_urls:
  - "https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/skill/reference/critique.md"
  - "https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/skill/reference/critique-rubric.md"
  - "https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/skill/SKILL.src.md"
  - "https://www.nngroup.com/articles/ten-usability-heuristics/"
  - "https://www.nngroup.com/articles/minimize-cognitive-load/"
  - "https://link.springer.com/book/10.1007/978-1-4419-8126-4"
  - "https://www.nngroup.com/articles/chunking/"
---
# impeccable Design Skill v4.13.2 - Critique Method and Rubric

**Confidence:** `practitioner` (src-072a, src-072b), integrating evidence-based cognitive-load and usability-heuristic rubrics (src-016, src-024, src-068a) into an operational AI review workflow.

Paul Bakaus's *impeccable* design skill (v4.13.2) ships a two-part critique architecture—**Critique Method** (`critique.md`) and **Critique Rubric** (`critique-rubric.md`)—designed to prevent shallow, anchored, or vague design reviews (src-072a, src-072b). Adapted to the Presentation Brain, it supplies the structural backbone for critiquing a deck and talk track: **separate holistic judgment from automated mechanical checks**, score cognitive load and applicable heuristics transparently, walk key audience personas through the material, and log every defect individually with P0–P3 severity and concrete fixes (src-072a, src-072b).

## Core ideas

- **Dual-assessment anti-anchoring architecture (practitioner):** *Critique Method* runs two isolated passes before synthesis: **Assessment A** (holistic design-director review covering specificity, hierarchy, cognitive load, emotional journey, heuristics, and persona walkthroughs) and **Assessment B** (deterministic automated checks and rendered visual evidence) (src-072a). Assessment A finishes before mechanical findings enter context so low-level lint flags do not anchor or narrow holistic judgment (src-072a).
- **Atomic, actionable findings with P0–P3 severity (practitioner):** Every defect is reported as its own numbered finding (`F1`, `F2`, ...) naming severity (P0–P3), heuristic, location, what is wrong, and concrete fix—never capped or bundled into vague summary prose—and, for each Nielsen heuristic scored below 4, the critique names the findings whose fixes earn its next point (src-072a).
- **8-item cognitive-load checklist anchored to working memory (practitioner, research-grounded):** *Critique Rubric* separates intrinsic, extraneous, and germane load and scores 8 checks—single focus, chunking (4 or fewer items per group), visual grouping, hierarchy, one thing at a time, minimal choices (4 or fewer visible options), working-memory bridges, and progressive disclosure—flagging 0–1 failures as low load, 2–3 as moderate, and 4+ as critical overload (src-072b, src-016, src-068a, src-068b).
- **0–4 heuristic scoring with mode applicability and persona red flags (practitioner):** Scores Nielsen's 10 usability heuristics on a 0–4 scale—allowing only Flexibility and Efficiency (7) and Help and Documentation (10) to be marked `n/a` on Persuade and Experience surfaces, with the total scaled to the reduced maximum, rather than forcing artificial numbers—and walks 2–3 relevant personas through the primary action to surface their red flags (src-072a, src-072b, src-024, src-028).

## How to apply it

1. **Separate holistic story/design critique from automated deck checks.** During [[Presentation Critique Flow (intake to story scoring to slide heuristics to prior]], evaluate the narrative arc, audience/forum specificity, visual hierarchy, and emotional journey *before* letting automated scripts (word counts, myth scans, time-budget math) anchor the review; then weave both into one prioritized synthesis (src-072a).
2. **Run the 8-item cognitive-load checklist on dense or pivotal slides.** Count simultaneous visual groups, competing options, and cross-slide memory bridges; any slide failing 4+ items becomes a P0/P1 simplification priority (src-072b, src-068b).
3. **Score only mode-applicable heuristics on a strict 0–4 scale.** Reserve 4 for genuinely strong execution; on Persuade or Experience decks, mark only the heuristics the method exempts (Flexibility and Efficiency; Help and Documentation) `n/a` instead of padding scores (src-072a, src-072b, src-024).
4. **Walk 2–3 concrete audience personas through the talk.** Test the deck and talk track through the eyes of actual room archetypes—such as the time-pressed executive decision-maker, the skeptical technical reviewer, or the non-native listener in the back row—to catch jargon barriers and missing proof (src-072a, src-072b).
5. **Close every critique with ranked, atomic fixes tied to score gains.** Give each defect an ID, slide/section location, P0–P3 severity, concrete rewrite/redesign move, and the exact next-point upgrade path so the presenter knows what to fix first when time is tight (src-072a).

## By forum and style

- **Executive decision decks and technical reviews (Operate / Read):** Highest payoff for the 8-item cognitive-load checklist, memory-bridge detection, jargon-barrier checks, and skeptical-persona walkthroughs (src-072b, src-028).
- **Keynotes, launches, and TED-style talks (Persuade / Experience):** Lean hardest on *design specificity* (adapting the method's test "could an unrelated product use it unchanged?" to ask whether an unrelated speaker could reuse these slides), *emotional journey* (peak-end rule, reassurance at high-stakes moments), and ruthless single-focus discipline (src-072a, src-028).
- **Pre-reads and asynchronous decks:** Cognitive-load scoring, hidden-navigation checks, and heuristic scoring transfer almost directly from web reading surfaces (src-072b).
- **Minimalist vs. content-rich styles:** Mode-applicability scoring prevents reviewers from unfairly penalizing a content-rich conference-room deck for failing minimalist keynote norms, or penalizing a minimalist stage deck for lacking async documentation (src-072a, src-072b, src-028).

## Boundary conditions and critiques

- **Web/UI critique tooling does not cover live speaking:** *impeccable*'s native Assessment B (`impeccable detect`, browser DOM overlays, CDP inspection) targets web markup and desktop apps, not slide files, vocal delivery, or live room pacing (src-072a). In the Presentation Brain, slide/talk-track scripts (`import_deck.py`, `plan_time_budget.py`, `scan_myths.py`, `score_critique.py`) play the deterministic Assessment B role instead. See [[impeccable targets web and app UI; slide-specific transfer of its rules needs bo]].
- **Degraded single-context warning:** *Critique Method* explicitly flags that running holistic review and deterministic checks inside one unisolated pass introduces anchoring bias; when single-context execution is unavoidable, declare the limitation openly rather than pretending full independence (src-072a).
- **Practitioner rubric, not a validated psychometric instrument:** While the cognitive-load items and Nielsen heuristics draw on empirical literature (src-016, src-024), the combined 0–4 scoring rubric and P0–P3 banding are practitioner evaluation mechanics that require domain judgment (src-072a, src-072b).

## Use in critiques

Embed this method directly inside [[Presentation Critique Flow (intake to story scoring to slide heuristics to prior]] and [[Visual and Data-Graphic Review Flow]]:

- **P0 (Unanchored synthesis failure):** Letting mechanical lint output (like raw slide word count) dictate the critique before evaluating audience, forum, story spine, and design specificity (src-072a).
- **P1 (Generic, bundled feedback):** Returning vague advice ("simplify slides and tighten narrative") without atomic findings, slide locations, P0–P3 severities, and concrete fixes (src-072a).
- **P1 (High cognitive-load slide, 4+ checklist failures):** Failing single focus, <=4 chunking, clear hierarchy, and working-memory continuity simultaneously (src-072b).
- **P2 (Forced rubric scores):** Scoring inapplicable UI heuristics on static slides instead of marking them `n/a` per surface mode (src-072a, src-072b, src-028).

## Related

- [[Design Restraint and Anti-Slop]]
- [[Presentation Modes Persuade, Read, Experience]]
- [[impeccable targets web and app UI; slide-specific transfer of its rules needs bo]]
- [[Usability Heuristics for Slides]]
- [[Nielsen Norman Group - Cognitive Load, Chunking, and Progressive Disclosure]]
- [[Cognitive Load and Chunking]]
- [[Presentation Critique Flow (intake to story scoring to slide heuristics to prior]]
- [[Visual and Data-Graphic Review Flow]]
- [[Audience, Forum, and Time Fit]]
