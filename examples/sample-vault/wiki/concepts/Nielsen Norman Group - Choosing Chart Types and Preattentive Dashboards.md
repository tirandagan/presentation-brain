---
type: "concept"
title: "Nielsen Norman Group - Choosing Chart Types and Preattentive Dashboards"
domain: "Storytelling-first presentation craft: narrative structure, talk-track writing, speaker delivery, and slides used as props, learned from the world's best TED, keynote, academic, and technical speakers (weighted toward those who use slides masterfully), adaptable from minimalist one-image slides to content-rich decks carried by a strong talk track, tuned to audience, forum, and time allotted, and grounded in rhetoric, narrative research, information design (Tufte), usability research (Nielsen Norman Group), impeccable's design principles, and delivery science"
status: "active"
created: "2026-05-16"
updated: "2026-05-16"
tags:
  - "domain/storytelling-first-presentation-craft-narrative-structure-talk-t"
  - "type/concept"
  - "confidence/evidence-based"
confidence: "evidence-based"
related:
  - "[[Graphical Perception and Chart Choice]]"
  - "[[Data as Story Context, Focus, and the One-Point Chart]]"
  - "[[Stephen Few - Show Me the Numbers]]"
  - "[[Colin Ware - Information Visualization Perception for Design]]"
  - "[[Tamara Munzner - Visualization Analysis and Design]]"
  - "[[Scott Berinato - Good Charts]]"
  - "[[Visual Hierarchy, Gestalt, and Scanning]]"
  - "[[NN g eyetracking and scanning evidence comes from screens and web pages; transfe]]"
  - "[[Which NN g web and screen findings transfer to projected slides in a live room,]]"
  - "[[Visual and Data-Graphic Review Flow]]"
source_urls:
  - "https://www.nngroup.com/articles/choosing-chart-types/"
  - "https://www.nngroup.com/articles/dashboards-preattentive/"
  - "https://doi.org/10.1080/01621459.1984.10478080"
  - "https://shop.elsevier.com/books/information-visualization/ware/978-0-12-812875-6"
  - "https://www.wiley.com/en-us/shop/general-introductory-mathematics/storytelling-with-data-a-data-visualization-guide-for-business-professionals-p-9781119002253"
  - "https://store.hbr.org/product/good-charts-updated-and-expanded-the-hbr-guide-to-making-smarter-more-persuasive-data-visualizations/10637"
  - "https://clauswilke.com/dataviz/"
  - "https://www.cs.ubc.ca/~tmm/vadbook/"
  - "https://doi.org/10.1109/TVCG.2013.234"
---
# Nielsen Norman Group - Choosing Chart Types and Preattentive Dashboards

**Confidence:** `evidence-based` for preattentive visual-processing principles in dashboards (src-069b, src-019a, src-064); `practitioner` for context-driven chart selection (src-069a, src-020).

Two Nielsen Norman Group articles—Kate Moran's "Choosing Chart Types: Consider Context" (2022) and Page Laubheimer's "Dashboards: Making Charts and Graphs Easier to Understand" (2017)—translate perceptual visualization research into practical defaults for UX reports, executive dashboards, and presentation decks (src-069a, src-069b). Together, they reinforce two rules that prevent most slide-chart failures: **default to familiar, context-matched chart forms** (bar, line, scatter) and **use one clean preattentive cue at a time** so key trends register instantaneously (src-069a, src-069b).

## Core ideas

- **Context governs chart choice (practitioner):** Moran's "3 Cs for Better Charts" series (Context, Clutter-free, Contrast) starts with communication context and the audience's question: what the chart must help them understand (src-069a). For explanatory stakeholder charts, sticking primarily to familiar bar charts, line charts, and scatterplots outperforms exotic visuals because audiences decode them immediately without instruction (src-069a, src-020).
- **Preattentive attributes speed pattern detection (evidence-based):** Laubheimer applies visual-perception science to show how human vision processes certain features—especially 2D spatial position, line length, color pop-out, and size—automatically before conscious reading begins (src-069b, src-019a, src-064).
- **Competing preattentive cues cancel pop-out (evidence-based):** Stacking multiple vivid preattentive attributes on one chart or multi-chart slide (bright colors plus varying shapes plus flashing callouts plus heavy borders) creates competing focal points that blunt pop-out and slow scanning, so preattentive emphasis should be used selectively (src-064).
- **Explanatory simplicity beats dashboard complexity on slides (practitioner):** Dashboards built for ongoing self-service monitoring pack many charts and filters onto one screen; slides built for a presentation must extract the single context-relevant chart and spotlight one clear contrast (src-069a, src-069b, src-062).

## How to apply it

1. **Default to bar, line, or scatterplot unless a stronger reason exists.** Match category comparisons to bar charts, continuous trends over time to line charts, and two-variable relationships to scatterplots before ever considering radar, treemap, or radial layouts (src-069a, src-019a).
2. **Design one unmistakable preattentive pop-out per chart.** Mute all supporting bars or lines to neutral gray and apply a single high-contrast color hue or bold length marker strictly to the target series or anomaly (src-069b, src-020).
3. **Never paste a live monitoring dashboard screenshot onto a slide.** Extract the one or two metrics driving your narrative, strip dashboard navigation chrome and filter widgets, and re-format labels for room projection (src-069a, src-069b, src-062).
4. **Reserve secondary attributes for clean grouping, not simultaneous alerts.** If color marks the focal bar, do not also vary texture, outline thickness, and marker shape on unrelated data points in the same view (src-069b, src-064).
5. **Pair context-matched charts with clutter removal and contrast.** Follow NN/g's 3 Cs sequence: pick the right form for the audience's question, delete non-essential chrome, and create clear contrast between focal data and background context (src-069a).

## By forum and style

- **Executive decision meetings and conference rooms:** Highest direct transfer—familiar bar/line charts with a single preattentive highlight let leaders grasp status, gaps, and outliers in seconds (src-069a, src-069b).
- **Operational and UX research reviews:** Directly matches NN/g's stakeholder-reporting setting; cleanly translates multi-widget analytics dashboards into focused decision visuals (src-069a, src-069b).
- **Pre-reads and asynchronous decks:** Familiar chart types and clean preattentive focal points are essential when no live speaker is present to explain unusual axes or hunt for the key bar (src-069a, src-069b).
- **Keynotes and persuasive stages:** Familiar forms remain safest when a chart is on screen only briefly; if you introduce an unconventional visual for dramatic novelty, pause to explain how to read it aloud first (src-069a).
- **Minimalist vs. content-rich styles:** Content-rich slides depend heavily on preattentive pop-out so the audience's eye lands on the right metric immediately; minimalist slides keep only the single familiar chart and focal contrast (src-069a, src-069b).

## Boundary conditions and critiques

- **Dashboard and report screen bias:** Both NN/g articles study close-up desktop screens, UX reports, and interactive operational dashboards rather than projected slides viewed across a room while a speaker talks (src-069a, src-069b). See [[NN g eyetracking and scanning evidence comes from screens and web pages; transfe]] and [[Which NN g web and screen findings transfer to projected slides in a live room,]].
- **Familiarity vs. specialist needs:** Defaulting strictly to bar, line, and scatter charts can under-serve scientific or engineering talks that genuinely need distribution plots, survival curves, or network diagrams (see [[Claus O. Wilke - Fundamentals of Data Visualization]] and [[Tamara Munzner - Visualization Analysis and Design]]) (src-065, src-066, src-069a).
- **Novelty and memorability trade-off:** Familiar minimalist bars optimize fast comprehension, but embellished and distinctive visuals proved more memorable in lab studies, including better recall after 2–3 weeks in one small study (see [[The Chartjunk Debate Embellishment and Memorability]]) (src-018a, src-018b, src-069a).

## Use in critiques

Apply these checks in [[Visual and Data-Graphic Review Flow]]:

- **P1 (Raw dashboard screenshot on a slide):** Unedited BI or analytics dashboard dropped onto a deck with tiny illegible widgets, competing KPIs, and no single focal message (src-069a, src-069b).
- **P1 (Preattentive overload):** Chart simultaneously uses five bright colors, mixed marker shapes, and heavy borders so nothing pops out immediately (src-069b, src-064).
- **P2 (Unjustified exotic chart type):** Radar chart, 3D donut, or tangled Sankey used for a simple comparison where a standard bar or line chart would read in two seconds (src-069a, src-019a).
- **P2 (Zero contrast between signal and context):** Every bar or line given identical color and visual weight, leaving the audience unsure which trend the speaker is arguing (src-069a, src-069b, src-020).

## Related

- [[Graphical Perception and Chart Choice]]
- [[Data as Story Context, Focus, and the One-Point Chart]]
- [[Stephen Few - Show Me the Numbers]]
- [[Colin Ware - Information Visualization Perception for Design]]
- [[Tamara Munzner - Visualization Analysis and Design]]
- [[Scott Berinato - Good Charts]]
- [[Visual Hierarchy, Gestalt, and Scanning]]
- [[NN g eyetracking and scanning evidence comes from screens and web pages; transfe]]
- [[Which NN g web and screen findings transfer to projected slides in a live room,]]
- [[Visual and Data-Graphic Review Flow]]
