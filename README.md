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
> (SSS+), and its 185 dated sources were verified fresh on 2026-12-08. It is
> advisory and read-only: it critiques and drafts, but it never changes your
> decks or publishes anything.

## What it does

- **Critiques a talk.** It scores the story first, then the slides against
  Nielsen Norman Group's 10 usability heuristics adapted for slides. It lists
  findings F1…Fn with P0-P3 severity, each with a fix and a source.
- **Fits the talk to the clock.** It computes a word budget at 130 words per
  minute, an intro, body, and close split, and a cut plan that drops whole
  modules. It never tells you to speak faster.
- **Matches slide density to the forum.** Ballroom keynote, technical talk,
  executive decision meeting, pre-read, or constrained formats: PechaKucha,
  Ignite, 3MT, lightning talks, and TED.
- **Catches presentation myths.** "93% of communication is nonverbal", the
  10-minute attention span, power posing, and more. It shows the research that
  replaces each one.
- **Answers craft questions with citations.** It draws on 116 works in its
  canon, including Duarte, Tufte, Nielsen Norman Group, Mayer, Reynolds,
  Minto, Alley, Rosling, and Lessig, plus 117 concept notes.
- **Helps you build a new talk.** Big idea, story spine, a talk track written
  for the ear, a slide storyboard, rehearsal plan, and Q&A prep.

## Quick start

You need Python 3.11 or newer. There are no runtime dependencies. Obsidian is
optional, for browsing the knowledge vault.

### Option A: Claude Code plugin (recommended)

Run these inside Claude Code:

```text
/plugin marketplace add tirandagan/presentation-brain
/plugin install presentation-brain@tirandagan-presentation-brain
```

Then run `/reload-plugins` or restart Claude Code. The plugin adds the
`presentation-brain` skill and its subagents: `presentation-secretary`, a
grounded question-answerer, and nine topic curators.

### Option B: the install script (Claude Code, Codex, Gemini CLI, and others)

```bash
git clone https://github.com/tirandagan/presentation-brain.git
cd presentation-brain
./install.sh                     # Claude Code: ~/.claude/skills/presentation-brain
./install.sh --target codex      # Codex and .agents runtimes: ~/.agents/skills/presentation-brain
./install.sh --target gemini     # Gemini CLI: ~/.gemini/skills/presentation-brain
./install.sh --target all        # every supported runtime
./install.sh --target custom --path <your-agent-skill-root>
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
`tests/fixtures/sample-deck.pptx`, a 5-minute keynote for a fictional company.

> **Verdict:** Blocked: at least one P0 finding must be fixed before this talk is ready.
>
> | ID | Severity | Location | Problem | Fix |
> |---|---|---|---|---|
> | F1 | P0 | talk track | Runs about 4.9 min at 130 wpm against a 4-minute talk slot (+22.0%). | Cut whole modules, never speak faster. To fit the slot, move: A customer story. |
> | F3 | P1 | talk track section 3 | Myth (folklore): attention drops after 10 minutes. | Plan deliberate changes of pace (story, demo, question) because they help engagement, not because of a fixed clock. |
> | F5 | P1 | slide 5 | 60 words on screen; above the 25-word guide for a keynote forum. | Keep one idea and a visual anchor on screen; move the words into the talk track. |
> | F8 | P2 | slide 8 ("Questions?") | The talk ends on a "Thank you" or "Questions?" slide. | End on your core contribution or the ask. |

Every finding in the full report names its sources, and the report ends with a
source list linked to `references/source-ledger.json`. The story and heuristic
scores are left for judgment: the scripts compute only what can be measured,
and the agent (or you) scores the rest using the vault's critique notes.

## Run the tools directly

The agent runs these for you, but they also work on their own. Run them from
the repo or the installed skill folder:

```bash
# 1. Import a deck (.pptx or Markdown) and its talk track
python3 scripts/import_deck.py --deck deck.pptx --talk-track talk.md --out presentation.json

# 2. Critique it against a brief (audience, forum, time), then render the report
python3 scripts/score_critique.py --presentation presentation.json --brief brief.json --out critique.json
python3 scripts/render_critique_report.py --critique critique.json --out critique.md

# Time budget and cut plan for a 15-minute slot with 5 minutes of Q&A
python3 scripts/plan_time_budget.py --minutes 15 --qa-buffer 5 --presentation presentation.json

# Myth scan on any text
python3 scripts/scan_myths.py --text-file talk.md
```

A minimal `brief.json` (the schema is in
`references/schemas/presentation-brief.schema.json`):

```json
{
  "title": "Why New Users Leave in Week One",
  "audience": "Product and growth leadership",
  "forum": "keynote",
  "time_minutes": 5,
  "qa_buffer_minutes": 1,
  "goal": "persuade"
}
```

`forum` is one of `keynote`, `technical`, `decision`, `pre-read`,
`ceremonial`, or `constrained-format`. `goal` is one of `inform`, `persuade`,
`inspire`, or `decide`. Tag the headings in your talk track `[core]`,
`[support]`, or `[optional]` so the cut plan knows what to protect.

To try the whole pipeline on the bundled sample, use
`tests/fixtures/sample-deck.pptx`, `tests/fixtures/sample-talk-track.md`, and
`tests/fixtures/sample-brief.json`.

## Browse the knowledge in Obsidian

Open `examples/sample-vault/` in Obsidian and start at `wiki/index.md`. The
vault holds:

- 117 concept notes, one per canon work or core idea (story, slides, data
  graphics, delivery, time, and myths);
- 11 flows, including the critique, time-cut, visual review, and Q&A prep
  flows;
- the open questions, evidence gaps, and experiments;
- the dated research pack that records how every source was checked.

Every concept note carries a confidence tag: `evidence-based`, `practitioner`,
`contested`, or `folklore`.

To start your own vault for a client or a team:

```bash
python3 -m pip install -e .
presentation-brain new acme --client-name "Acme Co" --owner "Your Name" --out-dir ~/presentation-brain-vaults
presentation-brain ingest --vault ~/presentation-brain-vaults/acme --file tests/fixtures/sample-source.md
presentation-brain synthesize --vault ~/presentation-brain-vaults/acme
presentation-brain report --vault ~/presentation-brain-vaults/acme --html-only
```

## How it stays honest

- **Dated sources:** 185 sources sit in `references/source-ledger.json`. Each
  has a URL, a retrieved date, a confidence level, and a refresh date for
  living documents.
- **Independent fact-check:** fresh-context auditors checked every factual
  claim in the authored vault notes against the ledger, and every correction
  was applied.
- **Contested and folklore labels:** contested ideas and folklore are marked as
  such, never stated as fact. The chartjunk debate, for example, is shown from
  both sides.
- **Tests:** 28 offline evals and the adapter test suite run in CI.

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
short verified quotes only. It never states a neuromyth as fact.

### Maturity gates

1. Scaffolded: the product shell, vault, source pack, scripts, tests, and demo exist.
2. Researched: dated, trustworthy sources replace placeholder research.
3. Domain-adapted: a real domain importer, synthesis, reports, fixtures, and tests exist.
4. Demo-verified: the sample vault regenerates deterministically, and reports cite sources.
5. Market-ready: the audit score is at least 90, with no critical failures.

Scores are capped by maturity, so a scaffold cannot become market-ready by
editing markdown alone. Check the current state with
`python3 scripts/audit_brain.py --require market-ready`.

### Research policy

Use official, primary, or publisher sources first. Use market or practitioner
sources only as supporting evidence. Record evidence in
`references/source-ledger.json`; prose-only research notes do not count.
Living documents are re-checked by their refresh date (next: 2027-03-08).

### Release

```bash
python3 scripts/package_release.py --version 0.1.0
python3 scripts/package_release.py --version 1.0.0 --release-type market-ready
```

Release packaging scans for secrets, local paths, symlinks, untracked drift,
and unsafe ZIP entries before it writes `dist/RELEASE_MANIFEST.json` and
`dist/SHA256SUMS`. A market-ready release also runs `scripts/audit_brain.py`.

## Contributing and support

Presentation Brain was created by Tiran Dagan (tdagan@stevens.edu).

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SUPPORT.md](SUPPORT.md), or open a
GitHub issue. Licensed under Apache-2.0; see
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for cited works.
