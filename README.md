# Presentation Brain

<p align="center">
  <img src="assets/svg/hero-frontispiece.svg" alt="Presentation Brain editorial frontispiece" width="100%"/>
</p>

**A presentation coach for your AI agent.** Give it your deck, your talk track,
and the room you are speaking in, and it critiques the whole talk. Story comes
first, then the slides, then the clock. Every finding comes with a fix and a
cited source.

It knows the craft of the world's best presenters, from TED and keynote stages
to lecture halls and boardrooms. It works with every slide style, from one
image per slide to dense decks carried by a strong talk track, and it tunes
its advice to your audience, forum, and time slot.

### See it in 25 seconds

https://github.com/user-attachments/assets/e6c0bb70-daeb-4b2d-85bd-39f74fb25003

> **Status:** maturity `market-ready`. The Brainstein audit scores it 100
> (SSS+), and its 202 dated sources were verified fresh (most recently on 2026-12-11). It is
> advisory and read-only: it critiques and drafts, but it never changes your
> decks or publishes anything.

## What it does

- **Interviews you before it advises.** It asks one question at a time: what
  the audience should do afterward, who is in the room, what is at stake, who
  will push back, and which of your own stories and proof make the point.
- **Critiques the whole talk, not just the slides.** It scores the story first,
  including whether the talk holds attention and leaves one moment people will
  remember. It asks about your delivery, nerves, rehearsal, and Q&A readiness.
  Then it checks the slides against Nielsen Norman Group's 10 usability
  heuristics adapted for slides. It lists findings F1…Fn with P0-P3 severity,
  each with a fix and a source.
- **Fits the talk to the clock.** It computes a word budget at 130 words per
  minute, an intro, body, and close split, and a cut plan that drops whole
  modules. It never tells you to speak faster.
- **Matches the talk to the forum and the setting.** Ballroom keynote,
  technical talk, executive decision meeting, pre-read, sales pitch, workshop,
  panel (as panelist or moderator), or constrained formats: PechaKucha, Ignite,
  3MT, lightning talks, and TED. In the room, remote, hybrid, or recorded.
- **Catches presentation myths.** "93% of communication is nonverbal", the
  10-minute attention span, power posing, and more. It shows the research that
  replaces each one.
- **Answers craft questions with citations.** It draws on 116 works in its
  canon, including Duarte, Tufte, Nielsen Norman Group, Mayer, Reynolds,
  Minto, Alley, Rosling, and Lessig, plus 119 concept notes.
- **Helps you build a new talk.** Big idea, story spine, a talk track written
  for the ear, a slide storyboard, a rehearsal plan sized to the stakes and the
  days you have left, and Q&A prep.

## Quick start

Your agent runs the bundled scripts with Python 3.11 or newer. There are no
other dependencies.

### Claude Code (recommended)

Run these inside Claude Code:

```text
/plugin marketplace add tirandagan/presentation-brain
/plugin install presentation-brain@tirandagan-presentation-brain
```

Then run `/reload-plugins` or restart Claude Code. The plugin adds the
`presentation-brain` skill and its subagents: `presentation-coach`, which
interviews and coaches speakers; `presentation-secretary`, a grounded
question-answerer; and nine topic curators.

### Codex, Gemini CLI, and other agents

```bash
git clone https://github.com/tirandagan/presentation-brain.git
cd presentation-brain
./install.sh --target codex      # or: gemini, claude, all
```

To remove it, run `./uninstall.sh` with the same `--target`.

## Use it from your agent

In Claude Code, type `/presentation-brain` (with the plugin:
`/presentation-brain:presentation-brain`), or just mention "Presentation
Brain" in your request. In other agents, ask them to use the
`presentation-brain` skill.

You get the best results when you include three things:

1. **The files:** a `.pptx` or Markdown deck, plus a talk track or script
   (`.md` or `.txt`). Without a talk track, it reads your speaker notes.
   Export Keynote or Google Slides decks to `.pptx` first.
2. **The room:** who is listening, and what kind of forum it is.
3. **The clock:** the time slot, and how much of it is Q&A.

If something is missing, it asks you, one question at a time, rather than
guessing. It never guesses your time slot or invents your stories.

If you tag the headings in your talk track `[core]`, `[support]`, or
`[optional]`, the cut plan knows which modules to protect. Tag `[intro]` and
`[close]` when your opening or close spans several headings. The same tags
work inside speaker notes.

### Example prompts

**Critique an existing talk**

```text
Use Presentation Brain to critique ~/talks/q3-review.pptx with the talk track in
~/talks/q3-notes.md. Audience: our executive team. Forum: decision meeting.
Slot: 20 minutes plus 10 minutes of Q&A. Goal: approve the budget.
```

```text
Before we touch the slides, score just the story of talk.md with Presentation Brain.
Is there one big idea? Does the structure fit a keynote?
```

```text
Run the Presentation Brain myth check on my speaker notes in notes.md.
```

**Fit the clock**

```text
My 30-minute conference slot just became 15. Using Presentation Brain, tell me
which modules of talk.md to cut. I'm not going to speak faster.
```

```text
Turn this deck into a 5-minute lightning talk. Give me the word budget, the
intro/body/close split, and what to drop.
```

```text
I'm doing a PechaKucha night: 20 slides, 20 seconds each. Rework my outline so
it fits the format.
```

**Shape a new talk**

```text
I'm giving a 12-minute keynote to 400 product managers on why onboarding fails.
Use Presentation Brain to find the big idea and draft a story spine.
```

```text
Rewrite the "three fixes" section of my script for the ear, not the eye:
shorter sentences, signposts, and a clear close.
```

```text
Which exemplar speakers fit a data-heavy talk for engineers, and what should I
borrow from each one?
```

**Slides and data graphics**

```text
Review the chart on slide 4 for graphical integrity and chart choice.
```

```text
This deck goes to the board as a pre-read and is also presented live. Should
it be a ballroom deck, a conference-room deck, or a handout?
```

**Ask the brain**

```text
Is the 10-minute attention span real? Cite your source.
```

```text
What does "recognition rather than recall" mean for slide design?
```

```text
Did Tufte say bullet points are always bad? What are the boundary conditions?
```

### What you get back

Here is part of the real report for the bundled sample talk. The deck is
[`tests/fixtures/sample-deck.pptx`](tests/fixtures/sample-deck.pptx), a
5-minute keynote for a fictional company, run through the
[Presentation Critique Flow](assets/template-brain/wiki/flows/Presentation%20Critique%20Flow%20(intake%20to%20story%20scoring%20to%20slide%20heuristics%20to%20prior.md).

> **Verdict:** Blocked: at least one P0 finding must be fixed before this talk is ready.
>
> | ID | Severity | Location | Problem | Fix |
> |---|---|---|---|---|
> | F1 | P0 | talk track | Runs about 4.9 min at 130 wpm against a 4-minute talk slot (+22.0%). | Cut whole modules, never speak faster. To fit the slot, move: A customer story. |
> | F3 | P1 | talk track section 3 | Myth (folklore): attention drops after 10 minutes. | Plan deliberate changes of pace (story, demo, question) because they help engagement, not because of a fixed clock. |
> | F5 | P1 | slide 5 | 60 words on screen; above the 25-word guide for a keynote forum. | Keep one idea and a visual anchor on screen; move the words into the talk track. |
> | F8 | P2 | slide 8 ("Questions?") | The talk ends on a "Thank you" or "Questions?" slide. | End on your core contribution or the ask. |

Every finding in the full report names its sources, and the report ends with a
source list linked to the [source ledger](references/source-ledger.json). The
story and heuristic scores are left for judgment: the scripts compute only what
can be measured, and the agent scores the rest using the vault's critique
notes.

## What's inside

| Component | Count | What it holds |
|---|---:|---|
| [Concept notes](assets/template-brain/wiki/concepts/_index.md) | 119 | The craft guidance: story, talk track, slides, data graphics, delivery, time, and exemplar speakers |
| [Canon](references/canon/_index.md) | 116 | One distilled evidence file per canon work, from Aristotle and Duarte to Tufte, Mayer, and Rosling |
| [Source notes](examples/sample-vault/wiki/sources/canon/) | 202 | One readable note per verified source: what it says, its link, and its confidence tag |
| [Source ledger](references/source-ledger.json) | 202 | The master record of every source and every verified claim |
| [Claim ledger](references/claim-ledger.md) | 54 | Key claims with a verdict: corroborated, single-source, contested, authoritative, or demoted |
| [Myths and folklore](assets/template-brain/wiki/concepts/Presentation%20Myths%20and%20Folklore.md) | 10 | The myths the critique flags, each with the research that replaces it ([registry](references/myth-registry.json)) |
| [Flows](assets/template-brain/wiki/flows/_index.md) | 12 | Step-by-step guides: the coaching interview, new presentation, critique, time cut, visual and data-graphic review, Q&A prep, claim verification |
| [Open questions](assets/template-brain/wiki/questions/_index.md) | 7 | The research questions the brain was built to answer, each with a decision rule |
| [Evidence gaps](assets/template-brain/wiki/gaps/_index.md) | 7 | Where the research runs out, stated plainly |
| [Experiments](assets/template-brain/wiki/experiments/_index.md) | 5 | Tests you can run, such as rebuilding one section in three slide styles and comparing recall |
| [Agents](agents/) | 11 | The speaker coach, the grounded secretary, and nine topic curators |
| [Evals](tests/eval_suite.json) | 40 | Test cases the brain must pass, 37 written for this domain |
| [Research pack](assets/template-brain/wiki/sources/research-pack-2026-12-08.md) | 1 | How every source was found and checked |
| [Confidence tags](references/CONFIDENCE_TAGS.md) | 4 | What `evidence-based`, `practitioner`, `contested`, and `folklore` mean |
| [Safety gates](references/safety-gates.md) | 1 | What the brain refuses to do, and why |

To browse it all in Obsidian, open the `examples/sample-vault/` folder as a
vault and start at [`wiki/index.md`](examples/sample-vault/wiki/index.md). Its
602 notes are joined by about 7,100 links, so the graph view shows how ideas,
speakers, and sources connect.

### Where the facts live

Every fact traces back to one file, the
[source ledger](references/source-ledger.json). Each of its 202 entries is one
source, with:

- a title naming the authors or speaker, year, and publisher, journal, or venue;
- a link and the date it was retrieved;
- the source type (primary, official, standards, market, practitioner, vendor);
- a confidence tag;
- the specific claims verified against it;
- a refresh date for living documents such as NN/g articles, W3C guidance, and
  AI slide-tool docs.

Concept notes cite ledger entries by id, such as `(src-014b)`, and the
[source notes](examples/sample-vault/wiki/sources/canon/) turn each entry into
a note you can read.

## How it stays honest

- **Dated sources:** 202 sources sit in the
  [source ledger](references/source-ledger.json). Each has a URL, a retrieved
  date, a confidence level, and a refresh date for living documents.
- **Independent fact-check:** fresh-context auditors checked every factual
  claim in the authored vault notes against the ledger, and every correction
  was applied.
- **Contested and folklore labels:** contested ideas and folklore are marked as
  such, never stated as fact. The chartjunk debate, for example, is shown from
  both sides.
- **Tests:** 40 offline evals and the adapter test suite run in CI.

## Reference

### Buyer

Speakers, founders, executives, consultants, educators, and researchers who
are creating a new presentation or reshaping an existing one. They want
sourced, style-aware guidance on story, talk track, slides, data graphics, and
delivery, plus a candid critique fitted to their audience, forum, and time
slot.

### Outputs

- Presentation Brief and Audience-Forum-Time Fit Card
- Story Spine and Big-Idea Statement with the chosen narrative structure
- Talk Track (script or beat sheet) with a per-section time budget
- Slide-by-Slide Storyboard that marks which beats get a slide, prop, or demo, and in what style
- Presentation Critique Report: story-first scoring, slide heuristics, F1..Fn findings with P0-P3 severity, and sourced rewrite suggestions
- Visual Design and Data-Graphic Audit (Tufte, graphical perception, NN/g, and the impeccable checklist)
- Slide Design System Card: type scale, color roles, grid, contrast, and chart rules for projection versus handout
- Time Budget and Cut Plan
- Style Match Card: the closest exemplar speakers and what to borrow from each
- Rehearsal Plan and Q&A Prep Sheet
- Myth-Check Report
- Exemplar Talk Dossiers: how the world's best speakers use, or skip, slides

### Boundaries

V1 is advisory and read-only. It does not edit your decks, mutate accounts or
systems, or publish anything. It does not re-host Tufte figures, NN/g paid
reports, book chapters, or talk transcripts; it gives summaries, links, and
short verified quotes only. It never states a neuromyth as fact. The full list
is in [Product Boundaries](docs/PRODUCT_BOUNDARIES.md).

### Maturity gates

1. Scaffolded: the product shell, vault, source pack, scripts, tests, and demo exist.
2. Researched: dated, trustworthy sources replace placeholder research.
3. Domain-adapted: a real domain importer, synthesis, reports, fixtures, and tests exist.
4. Demo-verified: the sample vault regenerates deterministically, and reports cite sources.
5. Market-ready: the audit score is at least 90, with no critical failures.

Scores are capped by maturity, so a scaffold cannot become market-ready by
editing markdown alone.

### Research policy

Use official, primary, or publisher sources first. Use market or practitioner
sources only as supporting evidence. Every source goes in the
[source ledger](references/source-ledger.json); prose-only research notes do
not count. Living documents are re-checked by their refresh date (next:
2027-03-08).

## Contributing and support

Presentation Brain was created by Tiran Dagan (tdagan@stevens.edu).

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SUPPORT.md](SUPPORT.md), or open a
GitHub issue. Licensed under Apache-2.0; see
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for cited works.
