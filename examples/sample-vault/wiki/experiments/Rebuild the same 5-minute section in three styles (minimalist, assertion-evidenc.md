---
type: "experiment"
title: "Rebuild the same 5-minute section in three styles (minimalist, assertion-evidenc"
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
  - "[[Ballroom, Conference Room, and Handout Slide Density by Forum]]"
  - "[[Assertion-Evidence Slides]]"
  - "[[Pictures on Screens, Words on Paper Handouts and Silent Reading]]"
  - "[[What Slide Research Shows Bullets and Seductive Details]]"
  - "[[The Chartjunk Debate Embellishment and Memorability]]"
  - "[[Presentation Modes Persuade, Read, Experience]]"
  - "[[Controlled evidence on minimalist vs text-rich slides for live business audience]]"
  - "[[When does Tufte's handout-first, high-density approach beat the Reynolds Duarte]]"
  - "[[For a given audience, forum, and time slot, when should a speaker go no-slides,]]"
  - "[[Time Budgets, Speaking Rate, and Constrained Formats]]"
source_urls:
  - "https://www.peachpit.com/store/presentation-zen-simple-ideas-on-presentation-design-9780135800911"
  - "https://www.wiley.com/en-us/shop/general-introductory-business-management/resonate-present-visual-stories-that-transform-audiences-p-9780470632017"
  - "https://link.springer.com/book/10.1007/978-1-4419-8279-7"
  - "https://www.ijee.ie/articles/Vol29-6/23_ijee2791ns.pdf"
  - "https://writing.engr.psu.edu/Garner_et_al_2016.pdf"
  - "https://www.wiley.com/en-us/shop/general-introductory-business-management/advanced-presentations-by-design-creating-communication-that-drives-action-2nd-edition-p-9781118347911"
  - "https://www.edwardtufte.com/book/the-cognitive-style-of-powerpoint-pitching-out-corrupts-within-ebook/"
  - "https://www.edwardtufte.com/notebook/powerpoint-does-rocket-science-and-better-techniques-for-technical-reports/"
  - "https://doi.org/10.1016/S0360-1315(03)00027-7"
  - "https://doi.org/10.1016/j.compedu.2012.01.013"
  - "https://doi.org/10.1037/a0026147"
  - "https://doi.org/10.1007/s10648-020-09522-4"
  - "https://doi.org/10.1145/1753326.1753716"
  - "https://doi.org/10.1109/TVCG.2013.234"
  - "https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/skill/SKILL.src.md"
  - "https://www.isca-archive.org/interspeech_2006/yuan06_interspeech.html"
---
# Rebuild the Same 5-Minute Section in Three Styles (Minimalist, Assertion-Evidence, and Handout-First) to Test Forum Fit

Confidence tag: practitioner. This controlled comparative experiment directly tests the brain's central anti-dogma claim in [[Ballroom, Conference Room, and Handout Slide Density by Forum]]: that no single slide school wins everywhere, and that minimalist, assertion-evidence, and dense handout-first designs trade off comprehension, recall, and standalone clarity depending on the forum (src-012, src-028).

## Hypothesis

Holding the core factual content and spoken word budget constant (one 5-minute section, ~650 words at 130 WPM per src-036e), rebuilding the same technical-business argument in three distinct styles will produce an interaction with forum rather than a single universal winner:
1. **Live technical/explanatory talk:** Assertion-evidence slides (full-sentence headline plus visual evidence; evidence-based, src-014a, src-014b) will outperform dense text slides on immediate comprehension and avoid speech suppression (evidence-based, src-015b) while giving non-expert listeners stronger conceptual scaffolding than sparse image-only slides.
2. **Live persuasive/keynote setting:** Minimalist visual-anchor slides (one concept per slide, zero decorative clutter; practitioner, src-011, src-049; Persuade mode in src-028) will keep attention on the speaker and match or beat denser styles on emotional engagement and 1-2 week recall of the core theme, provided visuals encode meaning rather than seductive details (evidence-based, src-015a, src-015d; recall trade-off in src-018a, src-018b).
3. **Asynchronous pre-read or executive analytical review:** The dense handout-first version (integrated prose, numbers, and high-resolution charts read silently before discussion; contested, src-022a, src-022b; Read mode in src-028) will substantially outperform minimalist and assertion-evidence decks when read without a live narrator.

## Method

1. **Lock the shared content spine and 5-minute talk track.** Draft one 650-word presentation section (verified at 5.0 minutes via `scripts/plan_time_budget.py --minutes 5`, targeting 130 WPM per src-036e) containing one clear thesis, two quantitative comparisons, one causal mechanism, and one recommendation. Keep every number, fact, and spoken sentence identical across the live conditions.
2. **Build three style variants cleanly—no strawmen.**
   - **Variant M (Minimalist ballroom):** 5-7 sparse visual-anchor slides following Reynolds and Duarte's *slide:ology* (src-011, src-049), <= 15 on-screen words per slide, zero gratuitous decorative clip art (src-015a, src-015d), designed in impeccable's Persuade mode (src-028).
   - **Variant A (Assertion-evidence):** 5 slides following Alley and Garner (src-014a, src-014b), each pairing a concise full-sentence takeaway headline with direct visual evidence (clean annotated chart or diagram) and zero topic-phrase bullet lists.
   - **Variant H (Handout-first / conference-room brief):** A dense, self-contained 1-2 page folded brief or structured 3-slide Read-mode executive pack integrating prose, full data tables, and annotated graphics following Tufte and Abela (src-022b, src-012, src-028).
3. **Validate each variant with the brain's adapter scripts.** Run `scripts/import_deck.py`, `scripts/score_critique.py`, and `scripts/scan_myths.py` on all three variants against their intended forum briefs to verify zero accessibility blockers, zero myths, and forum-appropriate density thresholds.
4. **Test across two forums (3 styles x 2 forums).**
   - **Forum 1 (Live spoken delivery):** Randomly assign participants (n >= 18, at least 6 per variant) to watch a matched 5-minute narrated delivery using Variant M, Variant A, or Variant H (with Variant H given a brief silent reading window before spoken synthesis per src-022b).
   - **Forum 2 (Standalone asynchronous read):** Randomly assign a separate participant group (n >= 18) to study Variant M, Variant A, or Variant H for 5 minutes with no spoken audio.
5. **Measure immediate comprehension, delayed recall, and cognitive load.** Immediately after exposure, administer a 6-item comprehension and misconception quiz (modeled on src-014b) plus a perceived cognitive-load and confidence survey. Re-test core takeaway recall 7-14 days later (modeled on src-018a).

## Measures

- **Immediate comprehension score (0-6):** factual accuracy, causal transfer, and absence of misconceptions (src-014b).
- **Spoken-channel retention (Forum 1 only):** recall of two facts delivered solely in speech to test for Wecker's speech-suppression effect (src-015b).
- **Delayed recall (7-14 days):** free recall of the central thesis and two key numbers (src-018a, src-018b).
- **Perceived cognitive load and usefulness:** 1-5 ratings on mental effort, clarity, and decision readiness, segmented by prior domain knowledge to detect expertise reversal or redundancy effects (src-015c).
- **Authoring reflection:** record whether building Variant A clarified the presenter's own mental model more than Variant M or H (testing src-014c).

## Success threshold

- In Forum 1 (live technical delivery), Variant A achieves the highest immediate comprehension (>= +15% over dense projected text without silent reading) and preserves >= 80% spoken-channel retention alongside Variant M.
- In Forum 2 (standalone pre-read), Variant H achieves >= 80% comprehension and outperforms Variant M by at least +30 percentage points, confirming that minimalist slides fail as standalone documents.
- Across both forums, the data produce a clear style-by-forum crossover rather than one variant dominating both settings—providing empirical input toward [[Controlled evidence on minimalist vs text-rich slides for live business audience]] and [[When does Tufte's handout-first, high-density approach beat the Reynolds Duarte]].

## Risks and confounds

- **Design-quality asymmetry (strawman bias):** If the author is stronger at minimalist design than Tufte-style tabular graphics, Variant M wins by execution rather than principle. Mitigation: have each variant reviewed through [[Visual and Data-Graphic Review Flow]] before testing so all three meet the craft floor.
- **Audience prior knowledge:** Verbal redundancy and brief printed phrases can help novices (evidence-based; src-015c) and non-native speakers (evidence-based; src-013) more than domain experts. Mitigation: record baseline expertise and stratify results.
- **Short 5-minute window:** A 5-minute slice captures local comprehension well but may under-sample fatigue effects that emerge in 30-to-60-minute board reviews. State the 5-minute scope explicitly when updating [[For a given audience, forum, and time slot, when should a speaker go no-slides,|the forum selection question]].

## Sources

- `src-011`, `src-049` (Reynolds *Presentation Zen* and Duarte *slide:ology* minimalist visual anchors; practitioner)
- `src-014a`, `src-014b`, `src-014c` (Alley & Garner assertion-evidence comprehension and presenter understanding; evidence-based)
- `src-012`, `src-022a`, `src-022b` (Abela forum-dependent density and Tufte handout-first silent reading; practitioner / contested)
- `src-015a`, `src-015b`, `src-015c`, `src-015d` (decorative graphics, speech suppression, verbal redundancy boundary, seductive details; evidence-based)
- `src-018a`, `src-018b` (chart embellishment and long-term memorability; evidence-based)
- `src-028`, `src-036e` (impeccable Persuade/Read modes and 130 WPM 5-minute word budget; practitioner / evidence-based)

## Related

- [[Ballroom, Conference Room, and Handout Slide Density by Forum]]
- [[Assertion-Evidence Slides]]
- [[Pictures on Screens, Words on Paper Handouts and Silent Reading]]
- [[What Slide Research Shows Bullets and Seductive Details]]
- [[The Chartjunk Debate Embellishment and Memorability]]
- [[Presentation Modes Persuade, Read, Experience]]
- [[Controlled evidence on minimalist vs text-rich slides for live business audience]]
- [[When does Tufte's handout-first, high-density approach beat the Reynolds Duarte]]
- [[For a given audience, forum, and time slot, when should a speaker go no-slides,]]
- [[Time Budgets, Speaking Rate, and Constrained Formats]]
