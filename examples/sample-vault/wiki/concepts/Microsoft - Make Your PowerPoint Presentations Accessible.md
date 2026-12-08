---
type: "concept"
title: "Microsoft - Make Your PowerPoint Presentations Accessible"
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
  - "[[Accessible Presentations]]"
  - "[[Typography, Color, and Layout for Projection]]"
  - "[[Design Basics Contrast, Repetition, Alignment, Proximity]]"
  - "[[Josef Albers - Interaction of Color]]"
  - "[[Audience, Forum, and Time Fit]]"
  - "[[Ballroom, Conference Room, and Handout Slide Density by Forum]]"
  - "[[Presentation Critique Flow (intake to story scoring to slide heuristics to prior]]"
  - "[[Visual and Data-Graphic Review Flow]]"
source_urls:
  - "https://support.microsoft.com/en-us/accessibility/powerpoint/make-your-powerpoint-presentations-accessible-to-people-with-disabilities"
  - "https://www.w3.org/WAI/teach-advocate/accessible-presentations/"
  - "https://www.w3.org/TR/WCAG22/"
---

# Microsoft - Make Your PowerPoint Presentations Accessible

Confidence tag: practitioner / vendor authoring guidance (Microsoft Support, living documentation, src-056), paired with normative accessibility standards from W3C WAI (src-029a) and WCAG 2.2 (src-029b). While W3C WAI governs inclusive speaking and room delivery, Microsoft's documentation provides the concrete file-authoring checklist needed so shared PowerPoint decks and exported PDFs actually work with screen readers, keyboard navigation, and assistive technologies.

## Core ideas

- **Use built-in slide layouts and unique slide titles (vendor / practitioner, src-056):** Screen readers rely on PowerPoint's native slide title placeholders and built-in layouts to build a navigable outline. Drawing arbitrary floating text boxes instead of using title placeholders makes decks difficult or impossible for blind users to skim.
- **Verify reading order explicitly (vendor / practitioner, src-056):** Assistive technology reads objects in layer/selection order rather than visual top-to-bottom order. Whenever a presenter adds or rearranges elements, the Reading Order pane must be audited so screen readers announce titles, graphics, and captions in logical sequence.
- **Write meaningful alt text and mark decorative shapes (vendor / practitioner, src-056):** Every informative photograph, diagram, and chart requires concise alternative text summarizing the insight it conveys; purely decorative lines or background shapes should be marked as decorative so screen readers skip them.
- **Use accessible links, tables, and high-contrast readable typography (vendor / practitioner, src-056; aligned with src-029b):** Replace raw URLs or "click here" with descriptive hyperlink text, keep tables simple with defined header rows (no split or merged cells), and enforce readable sans-serif fonts with high foreground-to-background contrast.
- **Run the Accessibility Checker before sharing (vendor / practitioner, src-056):** PowerPoint's built-in Accessibility Checker flags missing titles, missing alt text, low-contrast text, duplicate slide titles, and reading-order issues before a deck is distributed or exported to PDF.

## How to apply it

1. **Start from accessible built-in layouts.** Build slides with PowerPoint's native placeholders rather than deleting placeholders and inserting unlinked text boxes; give every slide a distinct, descriptive title (even if visually positioned off-canvas on a minimalist photo slide) (src-056).
2. **Author concise insight-driven alt text as you insert visuals.** For charts and diagrams, state the key takeaway and essential data relationship in alt text rather than merely writing "bar chart"; flag ornamental dividers as decorative (src-056, src-029a).
3. **Audit the Reading Order pane on every custom slide.** Confirm that the slide title comes first, followed by primary content in the exact order a listener should absorb it, and footer metadata last (src-056).
4. **Keep tables flat and hyperlinks descriptive.** Define a header row, avoid merged or nested table cells that confuse screen-reader row/column announcements, and embed meaningful link labels for any shared resource (src-056).
5. **Run Accessibility Checker and pair with live delivery checks.** Clear every Error and review every Warning in the Accessibility Checker, then verify WCAG 2.2 contrast ratios (src-029b) and plan spoken descriptions of visuals for the live room (src-029a).

## By forum and style

- **Shared pre-reads, board packs, and handouts (read mode):** Highest urgency—whenever stakeholders will open the PPTX or exported PDF independently, file-level titles, reading order, table headers, and alt text are mandatory (src-056, [[Accessible Presentations]]).
- **Executive conference rooms and consulting decks (content-rich):** Multi-box analytical layouts and complex tables are the top source of broken screen-reader reading order and merged-cell failures; audit the Reading Order pane closely (src-056).
- **Technical and academic talks (assertion-evidence):** Assertion headlines naturally satisfy unique-slide-title requirements; focus authoring checks on descriptive alt text for diagrams and plots (src-056, src-029a).
- **Keynote and ballroom stages (minimalist):** Minimalist image-only slides frequently omit title placeholders and alt text; add hidden/clean slide titles and image descriptions before sharing slides post-talk (src-056, src-029a).
- **Remote webinars:** Accessible PowerPoint files shared ahead of time let assistive-technology users follow along smoothly alongside live captions (src-029a, src-056).

## Boundary conditions and critiques

- **Tool-specific scope (vendor caveat, src-056):** Instructions target Microsoft PowerPoint's UI and Accessibility Checker; Keynote, Google Slides, and web slide frameworks share the same underlying structural goals (titles, alt text, reading order, contrast) but use different menus and export pipelines.
- **Automated checkers cannot judge quality (practitioner caveat, src-056):** PowerPoint's Accessibility Checker confirms that alt text *exists*—not that it accurately explains a chart—and cannot detect unverbalized visuals, fast speaking rate, or missing microphones in the live room (src-029a).
- **PDF export can still break tags:** Exporting via "Print to PDF" strips accessibility tags; always use PowerPoint's native tagged-PDF export option ("Save As" / "Create PDF" with document structure tags enabled) and verify the output (src-056, src-029a).
- **Living vendor documentation:** Menu paths and checker features update across Microsoft 365 releases and require periodic refresh verification.

## Use in critiques

- **P1 — Shared deck fails structural accessibility:** Flag any PowerPoint file intended for distribution that lacks unique slide titles, omits alt text on meaningful visuals, or fails PowerPoint's Accessibility Checker (src-056).
- **P1 — Scrambled reading order on custom layouts:** Flag multi-column or heavily edited slides where screen-reader order reads captions or footnotes before the headline (src-056).
- **P2 — Complex merged-cell tables and vague links:** Flag slides containing merged table cells without header rows or raw URLs / "click here" links in shared decks (src-056).
- **P2 — Checking the box without live delivery inclusion:** Flag teams that run PowerPoint's checker yet skip describing visuals aloud, expanding acronyms, or providing captions during the talk (src-029a, src-056).
- **P3 — Decorative clutter announced to screen readers:** Flag decorative background shapes or icons left unmarked as decorative so screen readers read out meaningless object names (src-056).

## Related

- [[Accessible Presentations]]
- [[Typography, Color, and Layout for Projection]]
- [[Design Basics Contrast, Repetition, Alignment, Proximity]]
- [[Josef Albers - Interaction of Color]]
- [[Audience, Forum, and Time Fit]]
- [[Ballroom, Conference Room, and Handout Slide Density by Forum]]
- [[Presentation Critique Flow (intake to story scoring to slide heuristics to prior]]
- [[Visual and Data-Graphic Review Flow]]
