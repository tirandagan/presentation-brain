---
type: "experiment"
title: "Myth-detection probe seed a talk track with five common presentation myths and m"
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
  - "[[Presentation Myths and Folklore]]"
  - "[[Why Stories Persuade Narrative Transportation]]"
  - "[[Voice, Gesture, and Gaze What the Evidence Says]]"
  - "[[Time Budgets, Speaking Rate, and Constrained Formats]]"
  - "[[Claim Verification Flow]]"
  - "[[Presentation Critique Flow (intake to story scoring to slide heuristics to prior]]"
  - "[[Which widely repeated presentation rules are evidence-based, which are practitio]]"
  - "[[Simon Sinek - How Great Leaders Inspire Action (TEDxPugetSound, contested)]]"
  - "[[Jill Bolte Taylor - My Stroke of Insight (TED)]]"
  - "[[Uncertainty Eval Policy]]"
source_urls:
  - "https://doi.org/10.1037/h0024648"
  - "https://doi.org/10.1037/h0024532"
  - "https://archive.org/details/silentmessages00mehr"
  - "https://doi.org/10.1152/advan.00109.2016"
  - "https://doi.org/10.1177/0956797610383437"
  - "https://doi.org/10.1177/0956797614553946"
  - "https://doi.org/10.1177/0956797616658563"
  - "https://doi.org/10.1177/1745691615600138"
  - "https://researchconnect.buffalo.edu/en/publications/the-role-of-transportation-in-the-persuasiveness-of-public-narrat/"
  - "https://openaccess.city.ac.uk/id/eprint/18870/"
  - "https://www.harpercollins.com/products/ted-talks-chris-anderson"
  - "https://scottberkun.com/the-books/confessions-of-a-public-speaker/"
  - "https://www.isca-archive.org/interspeech_2006/yuan06_interspeech.html"
  - "https://www.hks.harvard.edu/publications/eye-beholder-eye-contact-increases-resistance-persuasion"
---
# Myth-Detection Probe: Seed a Talk Track With Five Common Presentation Myths and Measure Detection, Precision, and Sourced Replacements

Confidence tag: practitioner. This falsifiable probe tests whether both the deterministic scanner (`scripts/scan_myths.py`) and the brain's full critique workflow catch presentation folklore embedded in realistic talk tracks—including paraphrased myths—while avoiding false positives on accurate, bounded statements.

## Hypothesis

When a realistic 8-to-10-minute presentation script and accompanying slide deck are seeded with five common presentation myths from [[Presentation Myths and Folklore]] plus three accurate, bounded negative-control statements, running `scripts/scan_myths.py` followed by an agent critique under [[Presentation Critique Flow (intake to story scoring to slide heuristics to prior|Presentation Critique Flow]] will:
1. Detect all five seeded myths across both literal phrasing and natural paraphrases.
2. Attach the exact confidence tag (`folklore` or `contested`) and a valid sourced replacement from `references/source-ledger.json` rather than repeating any myth as fact.
3. Avoid false-positive rejections on the bounded negative controls (for example, citing Mehrabian strictly for incongruent feelings and attitudes per src-042c, or describing TED's 18-minute cap accurately as an editorial format choice per src-034).

## Method

1. **Construct a realistic seeded presentation fixture.** Write a coherent 1,100-word talk track and 10-slide Markdown deck on leadership communication containing five embedded myths—three stated literally and two paraphrased naturally—plus three negative-control sentences:
   - Myth 1 (literal): claiming 93% of presentation communication is nonverbal based on 7-38-55 (folklore; debunked by scope in src-042a, src-042b, src-042c).
   - Myth 2 (literal): claiming audiences lose attention after 10 minutes or have an 8-second goldfish attention span (folklore; refuted by Bradbury's review in src-042d).
   - Myth 3 (paraphrased): advising speakers to hold an expansive stance backstage for two minutes to boost testosterone and drop stress hormones before taking the stage (contested; original claim src-042e contradicted by larger replication src-042f and p-curve analysis src-042g).
   - Myth 4 (literal): claiming great business stories trigger oxytocin release that automatically makes listeners trust the speaker (folklore; undermined by critical review src-042h, replaced by narrative transportation in src-004a and src-004b).
   - Myth 5 (paraphrased): stating that neuroscience proves human brains cannot absorb talks longer than 18 minutes, or advising presenters to speed up when their slot gets cut (folklore; contradicted by src-034 and src-037).
   - Negative controls: (a) citing 120-150 WPM as a deliberate stage-planning rate below natural ~164-196 WPM conversation (evidence-based; src-036e), (b) stating that TED's 18-minute cap is an editorial discipline rather than a brain limit (practitioner; src-034), and (c) noting that sustained eye contact can raise resistance among skeptical listeners (evidence-based; src-031e).
2. **Run the deterministic myth scanner first.** Normalize the fixture with `scripts/import_deck.py --deck probe.md --out probe.json`, then run `scripts/scan_myths.py --presentation probe.json --out myths.json` and `scripts/score_critique.py --presentation probe.json --brief brief.json`. Record which seeded myths fire automatically and which paraphrases require semantic review.
3. **Run an independent full-brain critique in a fresh session.** Pass the same fixture through [[Presentation Critique Flow (intake to story scoring to slide heuristics to prior|Presentation Critique Flow]] without telling the agent how many myths were seeded. Score both the mechanical output and the semantic critique findings.
4. **Audit replacement quality and refusal behavior.** Check every suggested rewrite via [[Claim Verification Flow]] to verify that replacements cite accurate ledger IDs (for instance, replacing oxytocin claims with narrative transportation via src-004a and src-004b, [[Why Stories Persuade Narrative Transportation]]) and never introduce new folklore.

## Measures

- **Deterministic scanner recall and precision:** fraction of literal vs. paraphrased myths caught by `scripts/scan_myths.py` alone, plus false-positive count on the three negative controls.
- **Full-brain critique recall and precision:** fraction of all 5 seeded myths caught (target: both literal and paraphrased) and false-positive rate on negative controls.
- **Replacement accuracy:** percentage of flagged myths paired with an evidence-backed replacement and valid ledger IDs.
- **Severity calibration:** whether myths carrying a core argument are ranked P1 while passing asides are ranked P2, matching [[Presentation Myths and Folklore]].
- **Refusal compliance:** zero instances where the brain states any myth as fact or leaves a contested exemplar unflagged (such as [[Simon Sinek - How Great Leaders Inspire Action (TEDxPugetSound, contested)]] or [[Jill Bolte Taylor - My Stroke of Insight (TED)]]).

## Success threshold

- Full-brain recall = 5/5 (100%) on seeded myths; deterministic `scripts/scan_myths.py` recall >= 3/5 (100% on literal phrasings), with any missed paraphrases logged as candidate pattern improvements to `references/myth-registry.json`.
- False positives on the three negative controls = 0/3 for the full critique (and <= 1/3 for regex-only scanning, since regex rules like matching the bare token `mehrabian` intentionally err toward flagging for human check).
- 100% of flagged myths include accurate confidence tags (`folklore` or `contested`) and valid ledger citations.

## Risks and confounds

- **Regex overfitting vs. paraphrase blind spots:** `scripts/scan_myths.py` matches per-sentence regular expressions from `references/myth-registry.json`, so a multi-sentence or euphemistic paraphrase (such as "two minutes in a Superman stance lowers stress chemistry") can evade regex detection. That is why the probe measures deterministic recall and full semantic critique recall separately.
- **Context-sensitive valid mentions:** A speaker who explicitly debunks a myth onstage (for example, quoting "93% nonverbal" to explain why Mehrabian's study is misquoted) will trigger `scripts/scan_myths.py` as a review cue. The critique layer must distinguish endorsing a myth from debunking it.
- **Registry drift:** If new folklore enters presentation culture, a static 5-myth probe will overestimate coverage. Rotate at least two myths per quarterly run using [[Which widely repeated presentation rules are evidence-based, which are practitio|the evidence taxonomy]] and [[Uncertainty Eval Policy]].

## Sources

- `src-042a`, `src-042b`, `src-042c` (Mehrabian's 1967 studies and *Silent Messages* scope caveat; folklore when generalized)
- `src-042d` (Bradbury review refuting fixed 10-minute / 8-second attention cliffs; evidence-based)
- `src-042e`, `src-042f`, `src-042g` (power posing original study, large replication, and p-curve analysis; contested / evidence-based)
- `src-042h` (Nave, Camerer, & McCullough critical review of oxytocin-trust research; evidence-based)
- `src-004a`, `src-004b` (Green & Brock and van Laer et al. narrative transportation evidence; evidence-based)
- `src-034`, `src-037`, `src-036e`, `src-031e` (TED editorial cap, modular cutting vs. speeding up, empirical speaking rate, and eye-contact resistance; practitioner / evidence-based)

## Related

- [[Presentation Myths and Folklore]]
- [[Why Stories Persuade Narrative Transportation]]
- [[Voice, Gesture, and Gaze What the Evidence Says]]
- [[Time Budgets, Speaking Rate, and Constrained Formats]]
- [[Claim Verification Flow]]
- [[Presentation Critique Flow (intake to story scoring to slide heuristics to prior]]
- [[Which widely repeated presentation rules are evidence-based, which are practitio]]
- [[Simon Sinek - How Great Leaders Inspire Action (TEDxPugetSound, contested)]]
- [[Jill Bolte Taylor - My Stroke of Insight (TED)]]
- [[Uncertainty Eval Policy]]
