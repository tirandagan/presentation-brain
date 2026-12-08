---
type: "concept"
title: "Cutting a Talk When Time Is Slashed"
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
  - "[[Presentation Critique Flow (intake to story scoring to slide heuristics to prior]]"
  - "[[Time Budgets, Speaking Rate, and Constrained Formats]]"
  - "[[How should a critique reprioritize fixes when the time allotted is cut in half]]"
  - "[[Presentation Myths and Folklore]]"
  - "[[Time-Cut Adaptation Flow]]"
  - "[[Rehearsal and Talk Preparation]]"
  - "[[Openings, Closings, and Empowerment Promises]]"
  - "[[Audience, Forum, and Time Fit]]"
source_urls:
  - "https://scottberkun.com/the-books/confessions-of-a-public-speaker/"
  - "https://www.informit.com/store/presenting-to-win-updated-and-expanded-edition-9780136933113"
  - "https://ocw.mit.edu/courses/res-tll-005-how-to-speak-january-iap-2018/"
  - "https://www.harpercollins.com/products/ted-talks-chris-anderson"
  - "https://www.nngroup.com/articles/progressive-disclosure/"
  - "https://www.isca-archive.org/interspeech_2006/yuan06_interspeech.html"
  - "https://storage.ted.com/tedx/manuals/tedx_speaker_guide.pdf"
---
# Cutting a Talk When Time Is Slashed

Confidence tag: practitioner. These rules come from experienced speakers and coaches (src-037, src-033a), not from controlled trials.

## Rules

1. Never speak faster. Cut content instead. Natural speech already runs fast (src-036e). Drop outer layers rather than talking faster (src-037).
2. Build in concentric modules: a 5-minute core, a 15-minute expanded version, and a 30-minute full version. Then a cut is a choice of layer, not an emergency edit (src-037).
3. Drop whole modules, not scattered sentences. Partial cuts leave orphaned references and broken transitions.
4. Protect the close. Keep the opening empowerment promise and the closing contribution intact (src-035), along with the one big idea (src-034).
5. Move secondary proof to the appendix. Deep data and backup proofs live in appendix slides so you can compress without losing them (src-033a). This is progressive disclosure applied to time (src-068c).
6. Re-time and rehearse the cut version with timed runs (src-081a). A cut you have never spoken aloud is not ready.

## Cut plan template

Tag every module core, support, or optional while drafting, then prepare three versions:

| Version | Keep | Move to appendix or Q&A |
|---|---|---|
| 100% (full slot) | Everything | Nothing |
| 50% | Big idea, opening promise, the 1-2 strongest evidence modules, and the close | Remaining support modules and secondary proofs |
| 25% (elevator) | Big idea, the single strongest proof, and the ask or close (the 30-second elevator test, src-033a) | Everything else |

Rank support modules by impact per minute. Cut the lowest first, and never cut the close.

## Worked example: the sample deck

`scripts/plan_time_budget.py` applies these rules to the bundled fixture (`tests/fixtures/sample-talk-track.md`, a keynote for a fictional company):

- Slot: 5 minutes minus a 1-minute Q&A buffer leaves 4:00, a budget of 520 words at 130 wpm.
- Talk track: 634 words in seven tagged modules, about 4:53. That is 22% over the slot, so the critique raises a P0 finding.
- 100% plan: move the support module "A customer story" (126 words) to the appendix or Q&A. The remaining 508 words run about 3:54 and fit.
- 50% plan: keep only the four core modules (336 words). That still exceeds the 260-word budget, so the plan says to tighten wording inside the core modules or cut a core module deliberately. It never says to speak faster.

## How a critique reprioritizes when time is halved

- An overrun of more than 10% of the slot becomes a P0 finding in the [[Presentation Critique Flow (intake to story scoring to slide heuristics to prior|Presentation Critique Flow]].
- Story fixes still outrank slide fixes. Recompute the word budget for the new slot ([[Time Budgets, Speaking Rate, and Constrained Formats]]).
- Slide polish findings (P2-P3) drop out when the talk must lose half its modules.
- See the open question [[How should a critique reprioritize fixes when the time allotted is cut in half]].

## Common failure modes

- Trimming every section a little, which keeps the structure but loses the strongest evidence.
- Deleting the close to save time, so the talk ends on a data slide.
- Leaving deleted slides referenced in the talk track ("as we saw earlier").
- Speeding up delivery. This is folklore; see [[Presentation Myths and Folklore]].

## Related

- [[Time-Cut Adaptation Flow]]
- [[Rehearsal and Talk Preparation]]
- [[Openings, Closings, and Empowerment Promises]]
- [[Audience, Forum, and Time Fit]]
