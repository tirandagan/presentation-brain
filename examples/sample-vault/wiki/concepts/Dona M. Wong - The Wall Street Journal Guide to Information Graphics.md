---
type: "concept"
title: "Dona M. Wong - The Wall Street Journal Guide to Information Graphics"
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
  - "[[Data-Ink, Chartjunk, and Graphical Integrity]]"
  - "[[Graphical Perception and Chart Choice]]"
  - "[[Data as Story Context, Focus, and the One-Point Chart]]"
  - "[[Stephen Few - Show Me the Numbers]]"
  - "[[Claus O. Wilke - Fundamentals of Data Visualization]]"
  - "[[Alberto Cairo - The Functional Art, The Truthful Art, and How Charts Lie]]"
  - "[[Typography, Color, and Layout for Projection]]"
  - "[[Accessible Presentations]]"
  - "[[Visual and Data-Graphic Review Flow]]"
source_urls:
  - "https://wwnorton.com/books/9780393347289"
  - "https://www.edwardtufte.com/book/the-visual-display-of-quantitative-information/"
  - "https://www.perceptualedge.com/library.php"
  - "https://www.wiley.com/en-us/shop/general-introductory-mathematics/storytelling-with-data-a-data-visualization-guide-for-business-professionals-p-9781119002253"
  - "https://clauswilke.com/dataviz/"
  - "https://wwnorton.com/books/9781324001560"
---
# Dona M. Wong - The Wall Street Journal Guide to Information Graphics

**Confidence:** `practitioner` (src-067), distilling newsroom editorial standards and Tufte-influenced chart hygiene into concrete do/don't rules (src-017, src-063).

Dona M. Wong's *The Wall Street Journal Guide to Information Graphics: The Dos and Don'ts of Presenting Data, Facts, and Figures* (1st ed., 2010, W. W. Norton) is a compact, workshop-style reference manual built from her work as graphics director at *The Wall Street Journal* (src-067). For presenters building financial, policy, or executive slides, its highest value is **crisp chart-hygiene execution**: zero baselines on bars, clean unit and currency formatting, consistent intervals, direct labeling, and palettes that survive both color blindness and monochrome printing (src-067).

## Core ideas

- **Newsroom baseline and scale hygiene (practitioner):** Bar charts must start at zero so bar lengths match true ratios; time-series axes must use consistent chronological intervals rather than silently compressing uneven dates; line charts should fill roughly two-thirds of the plot height so trends read clearly without exaggerated drama (src-067, src-017).
- **Direct, uncluttered labeling and copy style (practitioner):** Put units (`$`, `%`, `millions`) cleanly in the header or top axis tick rather than repeating symbols on every row, place labels directly on lines/bars, and keep typography restrained and upright rather than tilted diagonally (src-067, src-020).
- **Disciplined handling of tricky quantitative cases (practitioner):** Wong offers explicit formatting standards for missing data (break the line or clearly mark gaps rather than connecting across absent periods), big numbers with small changes, percentage vs. percentage-point phrasing, and consistent rounding (src-067).
- **Restrained, print-safe and color-blind-safe palettes (practitioner):** Design charts so the visual hierarchy still works in black-and-white or grayscale—using tonal contrast, restrained hue count, and subtle grays for secondary series (src-067, src-065).

## How to apply it

1. **Apply Wong's number-and-unit cleanup to every financial slide.** State the scale once in the subtitle or y-axis top label ("Revenue ($ millions)") instead of cluttering every data label with `$14.2M`, `$16.8M`, `$19.1M`, and keep decimal precision uniform down every column (src-067).
2. **Never connect lines across missing data points.** If a survey skipped a year or telemetry dropped out for a quarter, break the line or use a distinct dashed gap indicator so viewers do not misread an interpolated trend as measured data (src-067).
3. **Keep category labels horizontal and legible.** Switch crowded vertical bar charts with rotated diagonal x-axis text into clean horizontal bar charts so audiences read labels effortlessly from left to right (src-067).
4. **Distinguish percent change from percentage-point change explicitly.** Audit both chart annotations and spoken talk tracks so a rise from 10% to 12% is never vaguely called "up 2%" when you mean "+2 percentage points" or "+20% relative" (src-067).
5. **Run a monochrome test on executive handouts.** Print or preview financial and board slides in grayscale; if series lines collapse into indistinguishable grays, add luminance contrast and direct labels (src-067, src-065).

## By forum and style

- **Executive decision meetings and investor/financial decks:** Highest payoff. Wong's crisp unit formatting, zero-baseline bar discipline, and precise percentage/currency rules immediately project financial rigor (src-067).
- **Pre-reads, board packets, and printed handouts:** Matches the book's print-newspaper origins directly—monochrome safety and compact clean tables shine on paper (src-067).
- **Technical and policy briefings:** Strong fit for missing-data honesty, consistent axis intervals, and readable horizontal bar formatting (src-067).
- **Keynotes and persuasive stages:** Keep the scale honesty, direct labels, and clean unit copy, while enlarging type dramatically beyond newspaper-column dimensions for auditorium viewing (src-067).
- **Minimalist vs. content-rich styles:** Works quietly underneath both—micro-formatting hygiene (aligned decimals, clean units, upright labels) removes friction without dictating a single visual aesthetic (src-067).

## Boundary conditions and critiques

- **Print-first, 2010 conventions:** Published in 2010 from newspaper print production, some layout details assume narrow paper columns, static ink, and print-era typography rather than widescreen 16:9 projectors or interactive digital decks (src-067).
- **Rules-of-thumb without experimental citations:** Wong delivers crisp editorial dos and don'ts backed by newsroom experience rather than citing controlled perceptual psychology studies; pair with [[Graphical Perception and Chart Choice]] and [[Alberto Cairo - The Functional Art, The Truthful Art, and How Charts Lie]] for empirical grounding and statistical uncertainty (src-067, src-061c).
- **Light on narrative structure and live delivery:** Focuses on individual graphic craft rather than building a talk track, structuring a 20-minute story arc, or managing speaker-slide synchronization (src-067).

## Use in critiques

Apply Wong's chart-hygiene checklist in [[Visual and Data-Graphic Review Flow]]:

- **P0 (Broken baseline or hidden data gap):** Bar chart truncated above zero, uneven time intervals spaced equally along an x-axis, or line chart bridged smoothly across missing periods without disclosure (src-067, src-017).
- **P1 (Ambiguous percent/unit phrasing):** Headline or axis confuses percentage points with relative percent change, or omits currency/scale units altogether (src-067).
- **P2 (Rotated diagonal labels and repeated unit clutter):** Vertical bars forcing tilted 45-degree text where a horizontal bar chart would read cleanly, or redundant `$` / `%` symbols crowding every tick mark (src-067).
- **P2 (Grayscale collapse on handouts):** Color-only chart encoding that becomes unreadable when printed in black-and-white for an executive meeting (src-067, src-065).

## Related

- [[Data-Ink, Chartjunk, and Graphical Integrity]]
- [[Graphical Perception and Chart Choice]]
- [[Data as Story Context, Focus, and the One-Point Chart]]
- [[Stephen Few - Show Me the Numbers]]
- [[Claus O. Wilke - Fundamentals of Data Visualization]]
- [[Alberto Cairo - The Functional Art, The Truthful Art, and How Charts Lie]]
- [[Typography, Color, and Layout for Projection]]
- [[Accessible Presentations]]
- [[Visual and Data-Graphic Review Flow]]
