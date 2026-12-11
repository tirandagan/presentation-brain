# Claim Ledger

Rebuilt 2026-12-08 and extended 2026-12-11 (rows C043 to C054: remote and hybrid, panel, workshop, and memorability claims) from the answered research-question notes in `assets/template-brain/wiki/questions/`, the per-source `claims` in `references/source-ledger.json`, and `references/myth-registry.json`. Every source ID (`src-`, `mkt-`) resolves in `references/source-ledger.json`. Second sources are consistency checks unless they come from an independent official, primary, regulator, standards-body, vendor, or API source.

Policy: single-source marked; second source preferred for any generalization about what works on stage. Second-source rule: required for effectiveness claims, numeric rules of thumb (wpm, slide counts, time splits), research-derived principles, and fast-moving tool claims. Confidence policy: evidence-based, practitioner, contested, folklore.

## Verdicts

- `CORROBORATED`: two or more independent trustworthy sources agree within the stated boundary, or one meta-analysis pools independent studies. Papers from the same author or research group count as one source.
- `SINGLE-SOURCE`: one trustworthy source. Do not generalize beyond its population, forum, or format until a second independent source is recorded.
- `CONTESTED`: trustworthy sources disagree, or a replication failed. Present both sides and the boundary condition.
- `AUTHORITATIVE`: the claim states what an official standard, rulebook, or vendor document says. The issuing body is the authority, so no second source is required; refresh on the cadence in the source ledger.
- `DEMOTED`: folklore. Never state it as fact; use the sourced replacement in `references/myth-registry.json`. The second-source column shows whether the debunk itself is corroborated.

RQ numbers follow `seed_questions` in `specs/presentation-brain.yaml` (RQ01 to RQ06). RQ07 is the default highest-risk-claim question.

## Claims

| # | RQ | Claim | Confidence | Sources | Verdict | Second source |
|---|---|---|---|---|---|---|
| C001 | RQ01 | Choose slide density per forum (no-slides, minimalist, assertion-evidence, conference-room, handout-first) instead of one house style. | practitioner | src-012, src-011, src-022b, src-071b | CORROBORATED | src-022b (Tufte) and src-071b (NN/g) independently separate live-spoken decks from documents read alone |
| C002 | RQ01 | Text-dense slides shown during live speech suppress retention of the spoken message; brief keyword slides avoid the suppression. | evidence-based | src-015b | CORROBORATED | src-013 (Mayer: graphics plus narration beat narrated on-screen text) |
| C003 | RQ01 | Structurally irrelevant decorative images and anecdotes (seductive details) reduce learning and recall. | evidence-based | src-015d, src-015a | CORROBORATED | src-015a (Bartsch and Cobern) is independent of the src-015d meta-analysis |
| C004 | RQ01 | Brief printed key phrases paired with speech can help low-prior-knowledge audiences, so verbal redundancy is not universally harmful. | evidence-based | src-015c | CORROBORATED | src-015c is a meta-analysis pooling independent studies |
| C005 | RQ01 | Ceremonial, moral, and autobiographical addresses can drop slides entirely and let voice and story carry the room. | practitioner | src-110, src-086, src-116 | CORROBORATED | three independent exemplars (King, Stevenson, Jobs at Stanford); observational, no controlled comparison |
| C006 | RQ01 | Short formats constrain visuals: Three Minute Thesis allows exactly one static slide, and lightning talks enforce a hard 5-minute cutoff to force one point. | practitioner | src-036a, src-036d | AUTHORITATIVE | official format rules from the organizers |
| C007 | RQ02 | For analytical, engineering, and executive-decision meetings, a dense paper handout read silently before discussion beats a projected bullet deck. | contested | src-022b, src-021 | CONTESTED | src-051 (Doumont) defends message-title slides for rational technical audiences |
| C008 | RQ02 | Default bulleted slideware fragments analytical reasoning. | contested | src-022a | CONTESTED | src-051 argues Tufte conflates poor bullet habits with all slide-supported speaking |
| C009 | RQ02 | Sentence-assertion headlines with visual evidence beat topic-bullet slides on comprehension, misconceptions, cognitive load, and delayed recall in technical lectures (n=110). | evidence-based | src-014b, src-014a, src-014c | SINGLE-SOURCE | none independent: src-014a, src-014b, and src-014c all come from the Alley and Garner research group; student populations only |
| C010 | RQ02 | For ballroom and keynote persuasion, use one idea per slide and move the detail to a separate leave-behind. | practitioner | src-011, src-049 | CORROBORATED | src-049 (Duarte) is independent of src-011 (Reynolds) |
| C011 | RQ02 | Chart embellishment does not reduce immediate comprehension and can improve long-term recall, so "chartjunk always hurts" is one pole of a live debate. | contested | src-018a, src-018b, src-017 | CONTESTED | src-018b (Borkin et al.) supports src-018a (Bateman et al.); src-017 (Tufte) holds the opposing data-ink position |
| C012 | RQ03 | The principle shared by Rosling, Lessig, Urban, Meeker, Victor, and Duarte is separating the spoken narrative from the visual prop: each slide does one job speech cannot do alone. | practitioner | src-040, src-041a, src-083, src-107, src-105, src-049 | CORROBORATED | observed across six independent exemplars; mechanism supported by src-013 and src-015b; no controlled comparison exists |
| C013 | RQ03 | Presenters reading slides verbatim ranks among audiences' top presentation annoyances. | contested | mkt-11 | SINGLE-SOURCE | none: mkt-11 is an opt-in survey; src-015b supplies the mechanism, not the ranking |
| C014 | RQ03 | Extreme density (Meeker's 333 slides) can work in investor forums when the deck doubles as a reference archive and the speaker delivers a curated spoken synthesis. | contested | src-107 | SINGLE-SOURCE | none recorded; one exemplar |
| C015 | RQ04 | Gestalt proximity and similarity, visual hierarchy, and clutter removal transfer from screens to projected slides because they rest on human perception and working memory. | evidence-based | src-023b, src-023c, src-068a | CORROBORATED | src-064 (Ware, perception science) and src-016 (Sweller et al., cognitive load) are independent of NN/g |
| C016 | RQ04 | Plain language helps expert audiences too, so slide headlines and spoken explanations should avoid jargon. | evidence-based | src-070b | SINGLE-SOURCE | none recorded beyond NN/g |
| C017 | RQ04 | F-shaped scanning was measured on self-paced web pages and does not justify scannable text blocks on live slides. | practitioner | src-023d, src-015b | SINGLE-SOURCE | none: no live-room eyetracking is in the ledger (gap note "NN g eyetracking and scanning evidence comes from screens and web pages") |
| C018 | RQ04 | Four of Nielsen's ten heuristics apply to static slides (minimalist design, recognition over recall, real-world match, consistency); the interactive ones (undo, error recovery, help) do not. | practitioner | src-024 | SINGLE-SOURCE | none recorded |
| C019 | RQ04 | Lead with the bottom line in executive and decision decks; this fails when a persuasive talk deliberately builds toward a reveal. | practitioner | src-070a, src-009 | CORROBORATED | src-009 (Minto) is independent of src-070a (NN/g) |
| C020 | RQ04 | Slide text must meet WCAG 2.2 AA contrast (4.5:1 normal text, 3:1 large text, SC 1.4.3) and meaningful graphics need 3:1 (SC 1.4.11). Projectors wash out contrast, so treat these as floors. | evidence-based | src-029b | AUTHORITATIVE | W3C Recommendation; src-029a (W3C WAI) applies it to live events |
| C021 | RQ05 | Stories persuade through narrative transportation, which reduces counterarguing and shifts story-consistent beliefs. | evidence-based | src-004a, src-004b | CORROBORATED | src-004b (van Laer et al. meta-analysis, 76 studies) is independent of src-004a (Green and Brock) |
| C022 | RQ05 | Position along a common scale beats area and angle for quantitative accuracy. | evidence-based | src-019a | CORROBORATED | src-019b (Heer and Bostock crowdsourced replication) |
| C023 | RQ05 | Co-speech gestures reliably help listeners understand. | evidence-based | src-031a | CORROBORATED | src-031a is a meta-analysis pooling independent studies |
| C024 | RQ05 | Variation in pitch, intensity, and speaking rate predicts perceived charisma. | evidence-based | src-031c | SINGLE-SOURCE | none recorded |
| C025 | RQ05 | Cognitive restructuring, systematic desensitization, and skills training each reduce self-reported speech anxiety. | evidence-based | src-032b | CORROBORATED | src-032b is a meta-analysis pooling independent studies |
| C026 | RQ05 | Direct eye contact raises perceived credibility, but sustained eye contact increases resistance among listeners who already disagree. | contested | src-031d, src-031e | CONTESTED | src-031e (Chen et al.) limits src-031d (Beebe) |
| C027 | RQ05 | Myth: 93% of communication is nonverbal (Mehrabian 7-38-55). | folklore | src-042a, src-042b, src-042c | DEMOTED | src-042c is Mehrabian's own caveat (same author: an authority check, not independent corroboration) |
| C028 | RQ05 | Myth: attention falls off a cliff after 10 minutes, or audiences have an 8-second attention span. | folklore | src-042d | DEMOTED | SINGLE-SOURCE (a review of the primary lecture literature) |
| C029 | RQ05 | Myth: power posing raises testosterone and lowers cortisol. | contested | src-042e, src-042f, src-042g | CONTESTED | src-042g (independent p-curve) agrees with the failed replication src-042f; only self-reported feelings of power replicated |
| C030 | RQ05 | Myth: stories release oxytocin, which builds trust. | folklore | src-042h | DEMOTED | SINGLE-SOURCE (critical review); use narrative transportation (C021) instead |
| C031 | RQ05 | Myth: never put text on slides, as a universal rule. | contested | src-015b, src-015c, src-014b | CONTESTED | text walls suppress speech (src-015b), but brief redundancy helps some audiences (src-015c) and assertion headlines are full sentences (src-014b) |
| C032 | RQ05 | Myth: the 10/20/30 rule applies to every presentation. | folklore | src-057 | DEMOTED | SINGLE-SOURCE (Kawasaki scoped the rule to investor pitches) |
| C033 | RQ06 | When time is cut, drop whole modules instead of trimming every section evenly. | practitioner | src-037 | CORROBORATED | src-033a (Weissman: move deep data to an appendix) is independent of src-037 (Berkun) |
| C034 | RQ06 | Myth: speak faster when your time is cut. | folklore | src-037, src-016 | DEMOTED | src-016 (working-memory limits) is independent of src-037 |
| C035 | RQ06 | Natural American English conversation runs about 164 wpm per speaker turn and 196 wpm across elapsed conversation, so 120 to 150 wpm is a deliberate stage-planning target. | evidence-based | src-036e | SINGLE-SOURCE | none recorded: one corpus study (Switchboard telephone speech) |
| C036 | RQ06 | Myth: 150 wpm is natural speaking speed. | folklore | src-036e | DEMOTED | SINGLE-SOURCE (same corpus study as C035) |
| C037 | RQ06 | Budget roughly 10 to 20% of the talk for the opening, 70 to 85% for the body, and 5 to 10% for the close, and protect the close when cutting. | practitioner | src-030 | SINGLE-SOURCE | none for the percentages; src-035 (Winston) supports protecting the close only |
| C038 | RQ06 | Myth: 18 minutes is a neuroscience limit on attention. | folklore | src-034 | DEMOTED | src-042d (no fixed biological attention cliff) is independent of src-034 (TED's own guide calls the cap editorial) |
| C039 | RQ07 | Myth: people fear public speaking more than death. | folklore | mkt-01, mkt-02 | DEMOTED | mkt-02 (Dwyer and Davidson: death is the most common single top fear among students entering a speech course) is independent of mkt-01 (Chapman 2026: 28.9% afraid, ranked 51st) |
| C040 | RQ07 | Myth: 30 million PowerPoint presentations are given every day. | folklore | mkt-12 | DEMOTED | SINGLE-SOURCE (the figure is a 2001 Microsoft estimate quoted in The New Yorker; the ledger holds no underlying data) |
| C041 | RQ07 | Vendor ROI claims for AI slide tools (for example, a $1B productivity extrapolation from an in-product survey) are not independent evidence. | contested | mkt-09 | SINGLE-SOURCE | none: vendor-sponsored survey of 550 users, no independent replication |
| C042 | RQ07 | Current Copilot in PowerPoint and Gemini in Google Slides capabilities come from the vendors' own documentation. | practitioner | mkt-07, mkt-08 | AUTHORITATIVE | vendor documentation is the authority on current product behavior; refresh monthly per the ledger cadence |
| C043 | RQ01 | Poor audio makes listeners rate a speaker as less intelligent and the work as less important, so audio quality is a credibility issue in remote talks. | evidence-based | rmt-03 | SINGLE-SOURCE | none independent: two experiments in one paper |
| C044 | RQ01 | Short segments with a retrieval quiz after each (about 5.5 minutes) cut mind wandering in an online lecture from about 40% to about 19% of probes. | evidence-based | rmt-07 | SINGLE-SOURCE | none recorded: one study of one recorded lecture |
| C045 | RQ01 | Shorter course videos, under about 6 minutes, hold engagement better, and material planned for video beats lectures chopped up afterward. | evidence-based | rmt-08 | SINGLE-SOURCE | none recorded: log study measuring engagement, not learning |
| C046 | RQ01 | Video-call fatigue comes from close-up gaze, the effort of sending and reading cues, constant self-view, and reduced mobility. | contested | rmt-01, rmt-02 | CONTESTED | rmt-02 gives correlational support but shares an author with rmt-01, which was framed as untested theory |
| C047 | RQ01 | Hybrid meetings disadvantage remote attendees; invite remote people to speak first, allow one speaker at a time, and repeat in-room comments into a microphone. | practitioner | rmt-05, rmt-06 | CORROBORATED | rmt-04 (W3C) is independent of rmt-05 and rmt-06, which share an author |
| C048 | RQ01 | Remote meetings need a captioning plan (human captions when requested) and slides sent in an accessible original format, because screen sharing sends images screen readers cannot read. | practitioner | rmt-04 | AUTHORITATIVE | W3C Group Note on remote-meeting accessibility |
| C049 | RQ01 | Panelists should prepare three or four key messages with short examples, keep answers short, and pass the ball. | practitioner | pnl-01 | SINGLE-SOURCE | none independent: pnl-03 and pnl-04 share pnl-01's author |
| C050 | RQ01 | Panel moderators should tailor questions to each panelist rather than ask everyone the same question. | practitioner | pnl-02, pnl-03 | CORROBORATED | pnl-02 (Schwartzberg) is independent of pnl-03 (Arnold) |
| C051 | RQ01 | Reserve at least a quarter of a panel session for audience questions. | practitioner | pnl-05 | SINGLE-SOURCE | none recorded: one institutional quick-tips sheet |
| C052 | RQ01 | Groups with evenly shared turns outperform groups dominated by a few speakers, which supports balancing panel airtime. | evidence-based | pnl-09 | SINGLE-SOURCE | none recorded; the evidence is from group problem-solving tasks, applied to panels only by analogy |
| C053 | RQ01 | Workshops hold engagement best when instruction comes in 10 to 20 minute segments between learner activities. | practitioner | src-080 | SINGLE-SOURCE | none recorded for the segment length |
| C054 | RQ05 | Plan one deliberate memorable moment and a concrete, simple core message the audience can repeat. | practitioner | src-001, src-008 | CORROBORATED | src-008 (Heath and Heath) is independent of src-001 (Duarte) |

## Open Second-Source Targets

These `SINGLE-SOURCE` rows carry effectiveness claims or numeric rules of thumb, so the second-source rule applies. Each one is the next research target for its question.

- C009: an independent replication of assertion-evidence results outside the Alley and Garner group, ideally with professional audiences.
- C024: a second prosody-and-charisma study.
- C035 and C036: a second speaking-rate corpus, ideally of live public speech rather than telephone conversation.
- C037: a second source for the opening, body, and close time split.
- C017: live-room eyetracking of projected slides.
- C043, C044, C045: independent replications of the audio-credibility, interpolated-quiz, and video-length findings, ideally with business audiences.
- C051 and C053: a second source for the panel Q&A share and the workshop segment length.
