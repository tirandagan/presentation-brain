---
type: "flow"
title: "Time-Cut Adaptation Flow"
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
  - "[[Cutting a Talk When Time Is Slashed]]"
  - "[[Time Budgets, Speaking Rate, and Constrained Formats]]"
  - "[[How should a critique reprioritize fixes when the time allotted is cut in half]]"
  - "[[Audience, Forum, and Time Fit]]"
  - "[[Openings, Closings, and Empowerment Promises]]"
  - "[[Presentation Myths and Folklore]]"
  - "[[Q&A Prep Flow]]"
  - "[[Q&A Under Fire]]"
  - "[[Presentation Critique Flow (intake to story scoring to slide heuristics to prior]]"
  - "[[Whether TED-style 18-minute craft transfers to 5-minute lightning talks, 45-minu]]"
source_urls:
  - "https://www.isca-archive.org/interspeech_2006/yuan06_interspeech.html"
  - "https://www.mheducation.com/highered/product/the-art-of-public-speaking-lucas.html"
  - "https://scottberkun.com/the-books/confessions-of-a-public-speaker/"
  - "https://www.informit.com/store/presenting-to-win-updated-and-expanded-edition-9780136933113"
  - "https://ocw.mit.edu/courses/res-tll-005-how-to-speak-january-iap-2018/"
  - "https://www.harpercollins.com/products/ted-talks-chris-anderson"
  - "https://threeminutethesis.uq.edu.au/resources/competition-rules"
  - "https://www.pechakucha.com"
  - "https://www.ignitetalks.io/"
  - "https://www.plover.com/~mjd/perl/lightning-talks.html"
  - "https://www.pearson.com/en-gb/subject-catalog/p/the-pyramid-principle/P200000015259/9781292763255"
---
# Time-Cut Adaptation Flow

Confidence tag: practitioner. This flow compresses a presentation cleanly when the available slot shrinks—whether weeks ahead of a conference or ten minutes before stepping into a boardroom. Its governing rule is simple: cut whole modules and move proof to the appendix, never speak faster (practitioner; src-037, src-033a, [[Cutting a Talk When Time Is Slashed]]).

## Trigger

Run this flow when:
- A host, executive, or conference chair cuts the allotted slot (for example, 30 minutes cut to 15, or 20 minutes cut to 10).
- `scripts/score_critique.py` raises a P0 time-fit finding because the talk track overruns the talk slot by more than 10%.
- A speaker must adapt an existing talk to a constrained format such as Three Minute Thesis (src-036a), PechaKucha 20x20 (src-036b), Ignite (src-036c), a 5-minute lightning talk (src-036d), or a 30-second elevator pitch (src-033a).

## Inputs

- The current deck and talk track (or speaker notes), with body headings tagged `[core]`, `[support]`, or `[optional]` where available.
- Original and new total minutes allotted, plus the confirmed Q&A buffer and any constrained-format rule.
- The presentation brief: forum, audience, decision or goal, and non-negotiable closing ask.

## Steps

1. **Normalize the current deck and talk track.** Run `scripts/import_deck.py --deck <deck> --talk-track <talk.md> --out presentation.json` to extract slide counts, section word counts, and `[core]`, `[support]`, and `[optional]` tier tags. If sections are untagged, tag every body module before cutting: `[core]` for the single big idea and essential proof, `[support]` for secondary evidence or examples, and `[optional]` for tangents, extra case studies, and background history (practitioner; src-037).
2. **Compute the new word budget and tiered cut plans.** Run `scripts/plan_time_budget.py --minutes <new_total> --qa-buffer <qa> [--format <fmt>] --presentation presentation.json --out plan.json`. The planner uses 130 WPM by default (range 120-150 WPM, leaving pause and comprehension margin below the ~164-196 WPM natural conversational average; evidence-based, src-036e) and generates 100%, 50%, and 25% (elevator) cut plans that keep the opening, close, and `[core]` modules first (practitioner; see [[Time Budgets, Speaking Rate, and Constrained Formats]]).
3. **Protect the opening, the big idea, and the close.** Never solve an overrun by racing through or amputating the ending. Preserve an explicit empowerment promise or answer-first opening and a closing section representing roughly 5-10% of the new slot (evidence-based textbook guidance, src-030; practitioner, src-035, [[Openings, Closings, and Empowerment Promises]]). In executive decision forums, ensure the governing recommendation stays on the first substantive slide (practitioner; src-009).
4. **Drop whole modules in tier order, never trim one sentence per slide.** Remove `[optional]` modules first, then `[support]` modules, until the word count sits inside the 130 WPM budget (practitioner; src-037). Avoid shaving two lines off every slide—fragmented micro-cuts keep the same cognitive load while stripping transitions and clarity. If the protected `[core]` modules still exceed the budget (flagged by `plan_time_budget.py`), cut one core sub-point deliberately or tighten prose inside `[core]` rather than speeding up delivery.
5. **Move removed slides and evidence into a navigable appendix.** Do not delete valuable secondary evidence if Q&A remains on the agenda; relocate removed modules to labeled appendix slides after the closing slide so they stay ready for skeptical follow-ups (practitioner; src-033a, [[Q&A Prep Flow]]).
6. **Check constrained-format hard rules when crossing format boundaries.** If the cut shifts the talk into a fixed format, enforce its structural rules rather than shrinking a long deck proportionally (see [[Whether TED-style 18-minute craft transfers to 5-minute lightning talks, 45-minu|format transfer]]):
   - 3MT: strict 3:00 cap, one static slide, no animation or props (practitioner; src-036a).
   - PechaKucha 20x20: 20 image-driven slides auto-advancing every 20 seconds for 6:40 (practitioner; src-036b).
   - Ignite: 20 slides auto-advancing every 15 seconds for 5:00 (practitioner; src-036c).
   - Lightning talk: hard 5:00 cutoff focused on one single insight (practitioner; src-036d).
   - TED-style cap: up to 18 minutes built around one through-line (practitioner; src-034).
7. **Re-score the compressed version and rewrite the transitions.** Re-run `scripts/score_critique.py --presentation presentation_cut.json --brief brief_cut.json` and `scripts/render_critique_report.py` to confirm zero time-fit P0 findings, a healthy intro/body/close split (10-20% / 70-85% / 5-10%; src-030), and no orphaned references to deleted slides (see [[How should a critique reprioritize fixes when the time allotted is cut in half|reprioritizing under a 50% cut]]). Rewrite the bridge sentences around every removed module so the narrative arc still flows cleanly.
8. **Run at least two timed spoken rehearsals at normal pace.** Speak the compressed version aloud with a timer at a calm 120-150 WPM. If live delivery still exceeds 90% of the talk slot, drop one more module rather than accelerating.

## Outputs

- Tiered Cut Plan JSON from `scripts/plan_time_budget.py` showing 100%, 50%, and 25% kept vs. appendix modules.
- Revised talk track and deck order with rewritten transitions and zero time-fit P0 blockers in `scripts/score_critique.py`.
- Labeled Appendix Slide Index for any evidence moved out of the main flow.
- Verified timed rehearsal note confirming calm delivery within the new slot.

## Guardrails

- **Boundary condition:** Pre-read documents and asynchronous handouts do not need a live 130 WPM cut; instead, add an executive summary upfront and push detail into clearly labeled sections ([[Audience, Forum, and Time Fit]]).
- Never advise a speaker to "speak faster" or "skim these slides quickly" to fit a cut slot—rushing is flagged as folklore (M06 in `references/myth-registry.json`, [[Presentation Myths and Folklore]], src-037).
- Never cut the Q&A buffer silently without confirming with the host; if the total meeting shrinks, verify whether Q&A shrinks proportionally or stays fixed.
- Keep all edits advisory; produce a cut plan and revised draft rather than overwriting the operator's original deck.

## Related

- [[Cutting a Talk When Time Is Slashed]]
- [[Time Budgets, Speaking Rate, and Constrained Formats]]
- [[How should a critique reprioritize fixes when the time allotted is cut in half]]
- [[Audience, Forum, and Time Fit]]
- [[Openings, Closings, and Empowerment Promises]]
- [[Presentation Myths and Folklore]]
- [[Q&A Prep Flow]]
- [[Q&A Under Fire]]
- [[Presentation Critique Flow (intake to story scoring to slide heuristics to prior]]
- [[Whether TED-style 18-minute craft transfers to 5-minute lightning talks, 45-minu]]
