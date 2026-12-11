---
type: "flow"
title: "New Presentation Flow (brief to story spine to talk track to storyboard to rehea"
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
  - "[[Audience, Forum, and Time Fit]]"
  - "[[The Big Idea and the Audience as Hero]]"
  - "[[Narrative Structure Sparkline, Contrast, and the Arc]]"
  - "[[Answer-First Structure for Decision Forums]]"
  - "[[Talk-Track Writing for the Ear]]"
  - "[[Ballroom, Conference Room, and Handout Slide Density by Forum]]"
  - "[[Slides as Props, Not Teleprompters]]"
  - "[[Time Budgets, Speaking Rate, and Constrained Formats]]"
  - "[[Visual and Data-Graphic Review Flow]]"
  - "[[Presentation Critique Flow (intake to story scoring to slide heuristics to prior]]"
  - "[[Rehearsal and Talk Preparation]]"
  - "[[Q&A Prep Flow]]"
  - "[[Presentation Coaching Interview Flow]]"
  - "[[Strategic Narrative for Pitches and Launches]]"
  - "[[Sharon Bowman - Training from the BACK of the Room]]"
  - "[[Openings, Closings, and Empowerment Promises]]"
  - "[[Typography, Color, and Layout for Projection]]"
  - "[[Remote and Hybrid Presenting]]"
  - "[[Panel Discussions Panelist and Moderator Craft]]"
source_urls:
  - "https://www.wiley.com/en-us/shop/general-introductory-business-management/resonate-present-visual-stories-that-transform-audiences-p-9780470632017"
  - "https://www.pearson.com/en-gb/subject-catalog/p/the-pyramid-principle/P200000015259/9781292763255"
  - "https://www.harpercollins.com/products/ted-talks-chris-anderson"
  - "https://ocw.mit.edu/courses/res-tll-005-how-to-speak-january-iap-2018/"
  - "https://www.peachpit.com/store/presentation-zen-simple-ideas-on-presentation-design-9780135800911"
  - "https://www.wiley.com/en-us/shop/general-introductory-business-management/advanced-presentations-by-design-creating-communication-that-drives-action-2nd-edition-p-9781118347911"
  - "https://www.ijee.ie/articles/Vol29-6/23_ijee2791ns.pdf"
  - "https://www.edwardtufte.com/notebook/powerpoint-does-rocket-science-and-better-techniques-for-technical-reports/"
  - "https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/skill/SKILL.src.md"
  - "https://www.mheducation.com/highered/product/the-art-of-public-speaking-lucas.html"
  - "https://www.isca-archive.org/interspeech_2006/yuan06_interspeech.html"
  - "https://storage.ted.com/tedx/manuals/tedx_speaker_guide.pdf"
  - "https://scottberkun.com/the-books/confessions-of-a-public-speaker/"
  - "https://newworldlibrary.com/product/storyworthy"
  - "https://web.archive.org/web/20230529060159/https://medium.com/the-mission/the-greatest-sales-deck-ive-ever-seen-4f4ef3391ba0"
  - "https://www.informit.com/store/presenting-to-win-updated-and-expanded-edition-9780136933113"
  - "https://www.wiley.com/en-us/shop/general-introductory-business-management/training-from-the-back-of-the-room!-65-ways-to-step-aside-and-let-them-learn-p-9780787996628"
  - "https://www.toastmasters.org/magazine/magazine-issues/2023/oct/powerful-panelist"
  - "https://pmc.ncbi.nlm.nih.gov/articles/PMC3631699"
---
# New Presentation Flow (Brief to Story Spine to Talk Track to Storyboard to Rehearsal)

Confidence tag: practitioner. This flow builds a new presentation from a blank page in strict storytelling-first order: interview, big idea, narrative spine, spoken talk track, time budget, forum-matched storyboard, visual review, critique, and rehearsal. Opening slide software before Step 4 is the primary failure mode this workflow prevents (practitioner; src-011, src-001).

## Trigger

A speaker, founder, executive, researcher, or educator starts a new talk, pitch, lecture, panel, or executive briefing and wants a repeatable path from raw goal to rehearsed delivery.

## Inputs

- Presentation brief: target audience (prior knowledge, skepticism, stakes), forum (keynote, technical talk, executive decision meeting, pre-read, ceremonial, constrained format, sales pitch, workshop, or panel), delivery setting (in the room, remote, hybrid, or recorded), total time allotted plus Q&A buffer, primary goal (inform, persuade, inspire, or decide), the specific ask, and the speaker's natural style.
- The speaker's own material, gathered by interview rather than assumed: data, demo artifacts, customer or research stories, personal moments, and any mandatory constraints (brand system, room lighting, remote viewers, accessibility needs).

## Steps

1. **Interview the speaker and lock the brief.** Run [[Presentation Coaching Interview Flow]]: one question at a time, starting with the ask and the room, then the stakes, the likely objections, and the speaker's stories and proof. Record the answers in `brief.json` and confirm a short running brief before drafting a word (see [[Audience, Forum, and Time Fit]]). Run `scripts/plan_time_budget.py --minutes <total> --qa-buffer <qa> [--format <fmt>]` to compute the talk slot and target word budget at 130 WPM (range 120-150 WPM, grounded in empirical speaking-rate research showing natural speech runs faster at about 164-196 WPM, so 130 WPM preserves pauses and clarity; evidence-based, src-036e).
2. **Define one big idea and cast the audience as hero.** Draft one sentence naming the single idea offered as a gift to the audience and test it with the speaker (practitioner; src-034, [[The Big Idea and the Audience as Hero]]). Frame the audience as the hero and the speaker as the mentor guiding them across a turning point (practitioner; src-001). Confirm the idea passes a 30-second elevator test stating the audience benefit (practitioner; src-033a, see [[Time Budgets, Speaking Rate, and Constrained Formats]]).
3. **Choose the narrative structure that fits the forum.** Do not default to one universal arc:
   - Executive decision or board review: use Barbara Minto's answer-first Pyramid Principle framed by Situation, Complication, Question (practitioner; src-009, [[Answer-First Structure for Decision Forums]]).
   - Persuasive keynote or change talk: use Nancy Duarte's sparkline alternating between what is and what could be toward a clear call to action (practitioner; src-001, [[Narrative Structure Sparkline, Contrast, and the Arc]]).
   - Sales pitch or category narrative: open with an undeniable external shift rather than product features (practitioner; src-007, [[Strategic Narrative for Pitches and Launches]]).
   - Personal or ceremonial story: build causal "but/therefore" tension toward a five-second moment of change (practitioner; src-005).
   - Workshop or training: alternate 10-20 minute concept segments with learner activities (practitioner; src-080, [[Sharon Bowman - Training from the BACK of the Room]]).
   - Panel: prepare three or four key messages with short examples instead of a speech (practitioner; pnl-01, [[Panel Discussions Panelist and Moderator Craft]]).
4. **Draft the talk track for the ear and tag modular tiers.** Write a spoken script or structured beat sheet before designing visuals (see [[Talk-Track Writing for the Ear]]). Open with a promise of what listeners will understand or do by the end rather than a cold joke (practitioner; src-035); for personal, ceremonial, or TEDx talks, open on the story's stakes instead of a syllabus-style line, which can sound stiff ([[Openings, Closings, and Empowerment Promises]]). Build explicit verbal punctuation and signposts, plan one signature moment the audience will repeat (src-001, src-008), and end on the core contribution rather than "Thank you" or "Questions?" (practitioner; src-035). Allocate roughly 10-20% to the opening, 70-85% to the body, and 5-10% to the close (textbook synthesis; src-030). Tag body headings `[core]`, `[support]`, or `[optional]` so the talk is layered for clean time cuts (practitioner; src-037), and tag `[intro]` or `[close]` when the opening or close spans several headings.
5. **Select slide density by forum and storyboard beat by beat.** Match visual density to the room rather than copying one style everywhere (practitioner; src-012, [[Ballroom, Conference Room, and Handout Slide Density by Forum]]):
   - Keynote / ballroom: minimalist visual anchors, one idea per slide, mapped to impeccable's Persuade or Experience mode (practitioner; src-011, src-028).
   - Technical / scientific talk: assertion-evidence slides with a full-sentence headline and visual evidence, shown to improve comprehension and recall over topic-bullet slides in technical lectures (evidence-based, single research group; src-014b).
   - Executive conference room: structured, scannable action-title slides backed by an appendix, mapped to impeccable's Operate mode, or Read mode for standalone read-ahead decks (practitioner; src-012, src-028).
   - Data-heavy analytical review: handout-first brief with silent reading before discussion, keeping projection for high-resolution visuals (contested; src-022b).
   - Ceremonial or personal address, and panels: zero slides or sparse cues so attention stays on the speakers.
   - Remote, hybrid, or recorded: readable on a laptop or phone, something for the audience to do about every five or six minutes, and slides sent ahead in an accessible format (rmt-04, rmt-07; [[Remote and Hybrid Presenting]]).
   For each beat, decide whether a slide, a physical prop, a live demo, or a blank screen earns its place (see [[Slides as Props, Not Teleprompters]]).
6. **Build visuals and run the data-graphic and myth checks.** Draft slides or handouts from the storyboard, then run [[Visual and Data-Graphic Review Flow]] on every chart and layout. Export the draft deck and talk track into the normalized JSON model with `scripts/import_deck.py --deck <deck> --talk-track <talk.md> --out presentation.json`, then run `scripts/scan_myths.py --presentation presentation.json` to strip folklore before rehearsal.
7. **Run the full critique and time-budget verification.** Record your story and readiness judgment first, then score the draft with `scripts/score_critique.py --presentation presentation.json --brief brief.json --out critique.json` and render the report with `scripts/render_critique_report.py --critique critique.json --judgment judgment.json` ([[Presentation Critique Flow (intake to story scoring to slide heuristics to prior|Presentation Critique Flow]]). Fix all P0 and P1 findings (story before slides). If the word count overruns the slot by more than 10%, execute [[Time-Cut Adaptation Flow]] rather than planning to speak faster (practitioner; src-037).
8. **Rehearse aloud at the depth the stakes need, and prepare Q&A.** Scale rehearsal to stakes, novelty, and time rigidity (practitioner; src-034, [[Rehearsal and Talk Preparation]]): a flagship keynote, TEDx talk, or high-stakes pitch earns many timed spoken runs across outline, slide-synced, and dress-rehearsal stages until the through-line is internalized without sounding memorized (src-034, src-081a); a decision briefing drills the 30-second thesis, the opening two minutes, the key data transitions, and the hardest questions (src-037); a routine update needs one timed run. Finish with [[Q&A Prep Flow]] to build appendix slides and rehearse tough objections.

## Outputs

- Presentation Brief and Audience-Forum-Time Fit Card (`brief.json` plus a five-to-seven-line summary).
- One-sentence Big Idea and chosen Story Spine.
- Modular, time-budgeted Talk Track tagged `[core]`, `[support]`, and `[optional]`, verified with `scripts/plan_time_budget.py`.
- Critique Report from `scripts/score_critique.py` and `scripts/render_critique_report.py` with P0 blockers resolved.
- Agent-written Markdown deliverables, using the templates below.

## Deliverable templates (agent-written Markdown)

These deliverables have no generator script; write them as Markdown in the user's working directory.

- **Storyboard:** one row per beat: beat, talk-track section, what the audience sees (slide, prop, demo, or blank screen), why it earns its place, and minutes.
- **Style Match Card:** the speaker's natural register, the two or three closest exemplar speakers in the vault, and what to borrow and what to avoid from each.
- **Slide Design System Card:** type scale, color roles, grid, contrast targets (WCAG 2.2 floors, with projector headroom), and chart rules, separately for projection and handout (src-029b; [[Typography, Color, and Layout for Projection]]).
- **Rehearsal Plan:** one row per session: day, what to run aloud (full talk, opening, transitions, Q&A), who listens, and what to fix next, sized to the stakes and the days left.
- **Q&A Prep Sheet:** the hardest likely questions, a short answer for each, the appendix slide that backs it, and who in the room is likely to ask it (src-033b).

## Guardrails

- **Boundary condition:** For urgent 24-hour executive updates, compress Steps 2-5 into a one-page SCQ outline plus scannable action-title slides, but never skip the time-budget check or the opening and closing checks.
- Never open slide software to "figure out what to say"; draft the story spine and talk track first.
- Never build a single hybrid deck expected to serve both as a sparse keynote prop and a standalone read-ahead document; create a separate handout or appendix when readers need standalone detail.
- Never invent the speaker's stories, data, or quotes; draft lines are suggestions for the speaker to adapt.
- All adapter scripts are offline, advisory, and read-only on source files; never overwrite an operator's original deck in place.

## Related

- [[Presentation Coaching Interview Flow]]
- [[Audience, Forum, and Time Fit]]
- [[The Big Idea and the Audience as Hero]]
- [[Narrative Structure Sparkline, Contrast, and the Arc]]
- [[Answer-First Structure for Decision Forums]]
- [[Talk-Track Writing for the Ear]]
- [[Ballroom, Conference Room, and Handout Slide Density by Forum]]
- [[Slides as Props, Not Teleprompters]]
- [[Time Budgets, Speaking Rate, and Constrained Formats]]
- [[Visual and Data-Graphic Review Flow]]
- [[Presentation Critique Flow (intake to story scoring to slide heuristics to prior]]
- [[Time-Cut Adaptation Flow]]
- [[Rehearsal and Talk Preparation]]
- [[Q&A Prep Flow]]
- [[Remote and Hybrid Presenting]]
- [[Panel Discussions Panelist and Moderator Craft]]
