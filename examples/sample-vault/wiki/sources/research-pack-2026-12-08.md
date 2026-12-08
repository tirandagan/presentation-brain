---
type: "source"
title: "Research Pack 2026-12-08"
domain: "Storytelling-first presentation craft: narrative structure, talk-track writing, speaker delivery, and slides used as props, learned from the world's best TED, keynote, academic, and technical speakers (weighted toward those who use slides masterfully), adaptable from minimalist one-image slides to content-rich decks carried by a strong talk track, tuned to audience, forum, and time allotted, and grounded in rhetoric, narrative research, information design (Tufte), usability research (Nielsen Norman Group), impeccable's design principles, and delivery science"
status: "active"
created: "2026-12-08"
updated: "2026-12-08"
tags:
  - "domain/storytelling-first-presentation-craft-narrative-structure-talk-t"
  - "type/source"
  - "confidence/practitioner"
confidence: "practitioner"
related:
  - "[[wiki/sources/_index|Sources Hub]]"
  - "[[Source Intake Workflow]]"
  - "[[Claim Verification Flow]]"
  - "[[Research Refresh Flow]]"
  - "[[Presentation Myths and Folklore]]"
source_urls: []
---

# Research Pack 2026-12-08

Confidence tag: practitioner. This note records how the source ledger was built and checked. Each source keeps its own confidence value in the register below.

## Summary

On 2026-12-08 this brain captured 185 dated sources into `references/source-ledger.json`. 173 are canon sources covering 116/116 canon targets, and 12 are market sources. All 185 distinct URLs were confirmed: 181 by fetching them and 4 through Crossref metadata.

- A fresh-context verifier re-checked a random sample of 39 entries: 36 PASS, 2 FIX, and 1 FAIL. All corrections were applied.
- A full sweep fetched all 181 URLs captured by the track agents; the four sources added after the merge (src-042e to src-042h) were checked against Crossref instead. All 21 flagged items were resolved by hand.
- `brainstein research-audit` reached maturity `researched` with freshness `fresh` and no critical failures.

## Method

1. Six track agents (Antigravity CLI on Gemini 4 Neon, run as Herdr agents) each owned one slice of the canon. For every target they fetched a primary URL (publisher page, DOI, ted.com, official channel, nngroup.com, or w3.org) and recorded the title, edition, claims, and confidence. A seventh agent captured market evidence.
2. Every entry was retrieved on 2026-12-08. Books, papers, and recorded talks are `evergreen`. Living documents (45 of them: NN/g articles, W3C and WCAG, Microsoft docs, TED guidelines, format rules, impeccable, Tufte's notebook page, Echo Rivera's site, Toastmasters Pathways, and market data) carry `refresh_due` dates. The 33 canon living documents are listed in `references/current-requirements.md`; the 12 market sources are tracked in the ledger.
3. A fresh-context verifier agent, which had not seen the drafting, re-fetched a seeded random sample of about 20% per track (at least 3 entries each).
4. The orchestrator fetched every URL, checking HTTP status and whether the page text matched the cited title, then resolved each flag with a stronger check.
5. Merged entries were validated against the audit's ledger rules: a valid URL, an allowed `source_type`, an ISO `retrieved` date, a refresh date or `evergreen`, non-empty claims, and a confidence value.

The process follows [[Source Intake Workflow]] and [[Claim Verification Flow]]. Refreshes follow [[Research Refresh Flow]].

## Ledger profile

| Measure | Count |
|---|---|
| Sources | 185 |
| Canon targets covered | 116/116 |
| Primary / official / standards / vendor / practitioner / market | 127 / 42 / 2 / 1 / 1 / 12 |
| Evidence-based / practitioner / contested / folklore | 52 / 115 / 13 / 5 |
| Living documents with a refresh date | 45 |

## Verification record

### Fresh-context verifier

Batch 1 sampled 25 entries from the speakers, keynotes, storybooks, infodesign, and market tracks: 23 PASS, 1 FIX, 1 FAIL. Batch 2 sampled 14 entries from the slidebooks and delivery tracks, plus two impeccable entries: 13 PASS, 1 FIX, 0 FAIL.

| Batch | ID | Verdict | Issue | Resolution applied |
|---|---|---|---|---|
| 1 | src-048a | FIX | Linked Seven Stories Press page (/books/4743-a-man-without-a-country) is specifically the 20th Anniversary Edition (published November 4, 2… | title: A Man Without a Country ('Shapes of Stories'), Kurt Vonnegut, 20th Anniversary ed. (Seven Stories Press, 2025;… |
| 1 | src-061a | FAIL | Wrong work: Pearson program ID P200000003058 resolves to Discovering the Humanities (4th ed., 2020) by Henry M. Sayre (ISBN 9780137528196)… | url: https://www.peachpit.com/store/functional-art-an-introduction-to-information-graphics-978… |
| 2 | src-073b | FIX | Linked Internet Archive item (speakingupwithou0000abra) is the 2014 (2nd) edition (ISBN 9781465237385), not the stated 3rd ed. (2016, ISBN… | url: https://archive.org/details/speakingupwithou0000abra_g0b1_3ed; title: Speaking Up Without Freaking Out: 50 Techniques for Confident and Competent Presenting, M… |

### Full URL sweep

All 181 URLs captured by the track agents were fetched; the four sources added after the merge (src-042e to src-042h) were checked against Crossref instead. Pages returning HTTP 200 whose text contained at least 30% of the cited title's words passed automatically. The 21 flagged items were resolved as follows:

| Flag type | Count | Resolution |
|---|---|---|
| DOI resolver (bot-blocked or JavaScript page) | 8 | Crossref metadata: every DOI in the ledger returned the matching title |
| YouTube (JavaScript-rendered title) | 6 | oEmbed: titles and official channels confirmed (NVIDIA, Carnegie Mellon, Harvard, Apple, Stanford, Guy Kawasaki) |
| PDF (no HTML title) | 4 | First-page text extracted and matched to the cited work |
| W3C (403 to the sweep's client) | 2 | Re-fetched with curl: HTTP 200 with the expected page titles |
| Homepage with a short title | 1 | Official PechaKucha 20x20 homepage title matches the cited format |

### Changes after the merge

- Four myth-debunking sources were added after Crossref verification: src-042e (Carney, Cuddy and Yap 2010), src-042f (Ranehill et al. 2015), src-042g (Simmons and Simonsohn 2017), and src-042h (Nave, Camerer and McCullough 2015). They support [[Presentation Myths and Folklore]].
- Eight titles were renamed to remove characters that break wikilinks: file names in the impeccable titles and square brackets in the Karpathy title. The URLs and claims are unchanged.

### Excluded market claims

These claims were not admitted to the ledger because no primary source could be confirmed. Do not cite them.

| Claim | Why excluded |
|---|---|
| Gamma (gamma.app) has surpassed 100 million users and 400 million generated presentations worldwide. | Gamma's official website (gamma.app) and the referenced Business Wire announcement returned HTTP 403 Forbidden during direct verification, so exact u… |
| More than 61% of U.S. university students report fear of public speaking in Dwyer & Davidson (2012) with n=815. | The primary Taylor & Francis article (DOI 10.1080/08824096.2012.667772) returned HTTP 403/paywall on direct fetch; while Crossref confirmed bibliogra… |
| 30 million to 35 million PowerPoint presentations are given globally every day today. | Traces to an unsourced 2001 Microsoft estimate quoted in The New Yorker (mkt-12) with no published methodology, telemetry, or modern primary-source u… |
| Professionals spend an average of 1 to 2 hours preparing a standard corporate presentation, and over 80% of presenters… | Circulated on secondary marketing and presentation-tool blog roundups without traceable probability-sample methodologies or verifiable primary resear… |
| Current list pricing for Duarte corporate team workshops and TED Masterclass individual or organizational licenses. | Duarte corporate workshops require custom Statement of Work quotes rather than published list pricing, and TED Masterclass's purchase FAQ page return… |

## Source register

### Story, rhetoric, and narrative

| ID | Source | Type | Confidence | Retrieved | Refresh | URL | Concept note |
|---|---|---|---|---|---|---|---|
| src-001 | Resonate: Present Visual Stories that Transform Audiences, Nancy Duarte, 1st ed. (2010) | primary | practitioner | 2026-12-08 | evergreen | https://www.wiley.com/en-us/shop/general-introductory-business-management/resonate-present-visual-stories-that-transform-audiences-p-9780470632017 | [[The Big Idea and the Audience as Hero]] |
| src-002 | The Secret Structure of Great Talks, Nancy Duarte, TEDxEast (2011) | official | practitioner | 2026-12-08 | evergreen | https://www.ted.com/talks/nancy_duarte_the_secret_structure_of_great_talks | [[Narrative Structure Sparkline, Contrast, and the Arc]] |
| src-003a | On Rhetoric: A Theory of Civic Discourse, Aristotle (trans. George A. Kennedy), 2nd ed. (2007) | primary | evidence-based | 2026-12-08 | evergreen | https://books.google.com/books/about/On_Rhetoric.html?id=0mxVngEACAAJ | [[Rhetorical Foundations Ethos, Pathos, Logos, and Genre]] |
| src-003b | Poetics, Aristotle (trans. Malcolm Heath), Penguin Classics ed. (1996) | primary | evidence-based | 2026-12-08 | evergreen | https://www.penguinrandomhouse.com/books/260883/poetics-by-aristotle/ | [[Rhetorical Foundations Ethos, Pathos, Logos, and Genre]] |
| src-004a | The Role of Transportation in the Persuasiveness of Public Narratives, Melanie C. Green and Timothy C. Brock,… | primary | evidence-based | 2026-12-08 | evergreen | https://researchconnect.buffalo.edu/en/publications/the-role-of-transportation-in-the-persuasiveness-of-public-narrat/ | [[Why Stories Persuade Narrative Transportation]] |
| src-004b | The Extended Transportation-Imagery Model: A Meta-Analysis of the Antecedents and Consequences of Consumers'… | primary | evidence-based | 2026-12-08 | evergreen | https://openaccess.city.ac.uk/id/eprint/18870/ | [[Why Stories Persuade Narrative Transportation]] |
| src-005 | Storyworthy: Engage, Teach, Persuade, and Change Your Life through the Power of Storytelling, Matthew Dicks,… | primary | practitioner | 2026-12-08 | evergreen | https://newworldlibrary.com/product/storyworthy | [[Personal Story Craft Stakes and the Five-Second Moment]] |
| src-006 | How to Tell a Story: The Essential Guide to Memorable Storytelling from The Moth, The Moth, Meg Bowles, Cathe… | primary | practitioner | 2026-12-08 | evergreen | https://www.penguinrandomhouse.com/books/635183/how-to-tell-a-story-by-meg-bowles-catherine-burns-jenifer-hixson-sarah-austin-jenness-and-kate-tellers-foreword-by-padma-lakshmi-introduction-by-chenjerai-kumanyika/ | [[Live Storytelling Without Notes]] |
| src-007 | The Greatest Sales Deck I've Ever Seen, Andy Raskin, Medium / The Mission (2016) | primary | practitioner | 2026-12-08 | evergreen | https://web.archive.org/web/20230529060159/https://medium.com/the-mission/the-greatest-sales-deck-ive-ever-seen-4f4ef3391ba0 | [[Strategic Narrative for Pitches and Launches]] |
| src-008 | Made to Stick: Why Some Ideas Survive and Others Die, Chip Heath and Dan Heath, 1st ed. (2007) | primary | practitioner | 2026-12-08 | evergreen | https://www.penguinrandomhouse.com/books/77687/made-to-stick-by-chip-heath-and-dan-heath/ | [[Making Ideas Stick]] |
| src-009 | The Pyramid Principle: Logic in Writing and Thinking, Barbara Minto, 3rd ed. (2009) | primary | practitioner | 2026-12-08 | evergreen | https://www.pearson.com/en-gb/subject-catalog/p/the-pyramid-principle/P200000015259/9781292763255 | [[Answer-First Structure for Decision Forums]] |
| src-010 | Words Like Loaded Pistols: Rhetoric from Aristotle to Obama, Sam Leith, US ed. (2012; UK 2011) | primary | practitioner | 2026-12-08 | evergreen | https://www.hachettebookgroup.com/titles/sam-leith/words-like-loaded-pistols/9781541603738/ | [[Talk-Track Writing for the Ear]] |
| src-043a | De Oratore (Books I-II), Marcus Tullius Cicero (trans. E. W. Sutton and H. Rackham), Loeb Classical Library 3… | primary | practitioner | 2026-12-08 | evergreen | https://www.loebclassics.com/display/marcus_tullius_cicero-de_oratore/1942/pb_LCL348.1.xml | [[Cicero and Quintilian - The Five Canons of Rhetoric]] |
| src-043b | The Orator's Education (Institutio Oratoria), Volume I: Books 1-2, Quintilian (trans. Donald A. Russell), Loe… | primary | practitioner | 2026-12-08 | evergreen | https://www.loebclassics.com/display/LCL124/2002/volume.xml | [[Cicero and Quintilian - The Five Canons of Rhetoric]] |
| src-044a | Story: Substance, Structure, Style, and the Principles of Screenwriting, Robert McKee, 1st ed. (1997) | primary | practitioner | 2026-12-08 | evergreen | https://mckeestory.com/books/story | [[Robert McKee - Story and Storynomics]] |
| src-044b | Storynomics: Story-Driven Marketing in the Post-Advertising World, Robert McKee and Thomas Gerace, 1st ed. (2… | primary | practitioner | 2026-12-08 | evergreen | https://www.hachettebookgroup.com/titles/robert-mckee/storynomics/9781538727935/ | [[Robert McKee - Story and Storynomics]] |
| src-045 | The Story Factor: Inspiration, Influence, and Persuasion through the Art of Storytelling, Annette Simmons, 3r… | primary | practitioner | 2026-12-08 | evergreen | https://www.hachettebookgroup.com/titles/annette-simmons/the-story-factor/9781541673496/ | [[Annette Simmons - The Story Factor]] |
| src-046 | Stories That Stick: How Storytelling Can Captivate Customers, Influence Audiences, and Transform Your Busines… | primary | practitioner | 2026-12-08 | evergreen | https://www.kindrahall.com/stories-that-stick-storytelling-business | [[Kindra Hall - Stories That Stick]] |
| src-047 | Building a StoryBrand 2.0: Clarify Your Message So Customers Will Listen, Donald Miller, 2nd ed. (2025) | primary | practitioner | 2026-12-08 | evergreen | https://storybrand.com/building-a-storybrand-2-0/ | [[Donald Miller - Building a StoryBrand 2.0]] |
| src-048a | A Man Without a Country ('Shapes of Stories'), Kurt Vonnegut, 20th Anniversary ed. (Seven Stories Press, 2025… | primary | practitioner | 2026-12-08 | evergreen | https://www.sevenstories.com/books/4743-a-man-without-a-country | [[Kurt Vonnegut - Shapes of Stories and Reagan et al. Emotional Arcs (EPJ Data Sci]] |
| src-048b | The Emotional Arcs of Stories Are Dominated by Six Basic Shapes, Andrew J. Reagan, Lewis Mitchell, Dilan Kile… | primary | evidence-based | 2026-12-08 | evergreen | https://doi.org/10.1140/epjds/s13688-016-0093-1 | [[Kurt Vonnegut - Shapes of Stories and Reagan et al. Emotional Arcs (EPJ Data Sci]] |

### Slides, visual design, and slide research

| ID | Source | Type | Confidence | Retrieved | Refresh | URL | Concept note |
|---|---|---|---|---|---|---|---|
| src-011 | Presentation Zen: Simple Ideas on Presentation Design and Delivery, Garr Reynolds, 3rd ed. (2019/2020) | primary | practitioner | 2026-12-08 | evergreen | https://www.peachpit.com/store/presentation-zen-simple-ideas-on-presentation-design-9780135800911 | [[Slides as Props, Not Teleprompters]] |
| src-012 | Advanced Presentations by Design: Creating Communication that Drives Action, Andrew V. Abela, 2nd ed. (2013) | primary | practitioner | 2026-12-08 | evergreen | https://www.wiley.com/en-us/shop/general-introductory-business-management/advanced-presentations-by-design-creating-communication-that-drives-action-2nd-edition-p-9781118347911 | [[Ballroom, Conference Room, and Handout Slide Density by Forum]] |
| src-013 | Multimedia Learning, Richard E. Mayer, 3rd ed. (2020) | primary | evidence-based | 2026-12-08 | evergreen | https://doi.org/10.1017/9781316941355 | [[Multimedia Learning Coherence, Signaling, Redundancy, Modality]] |
| src-014a | The Craft of Scientific Presentations: Critical Steps to Succeed and Critical Errors to Avoid, Michael Alley,… | primary | evidence-based | 2026-12-08 | evergreen | https://link.springer.com/book/10.1007/978-1-4419-8279-7 | [[Assertion-Evidence Slides]] |
| src-014b | How the Design of Presentation Slides Affects Audience Comprehension: A Case for the Assertion-Evidence Appro… | primary | evidence-based | 2026-12-08 | evergreen | https://www.ijee.ie/articles/Vol29-6/23_ijee2791ns.pdf | [[Assertion-Evidence Slides]] |
| src-014c | Slide Structure Can Influence the Presenter's Understanding of the Presentation's Content, Joanna K. Garner &… | primary | evidence-based | 2026-12-08 | evergreen | https://writing.engr.psu.edu/Garner_et_al_2016.pdf | [[Assertion-Evidence Slides]] |
| src-015a | Effectiveness of PowerPoint presentations in lectures, Robert A. Bartsch & Kristi M. Cobern (2003) | primary | evidence-based | 2026-12-08 | evergreen | https://doi.org/10.1016/S0360-1315(03)00027-7 | [[What Slide Research Shows Bullets and Seductive Details]] |
| src-015b | Slide presentations as speech suppressors: When and why learners miss oral information, Christof Wecker (2012) | primary | evidence-based | 2026-12-08 | evergreen | https://doi.org/10.1016/j.compedu.2012.01.013 | [[What Slide Research Shows Bullets and Seductive Details]] |
| src-015c | Verbal redundancy in multimedia learning environments: A meta-analysis, Olusola O. Adesope & John C. Nesbit (… | primary | evidence-based | 2026-12-08 | evergreen | https://doi.org/10.1037/a0026147 | [[What Slide Research Shows Bullets and Seductive Details]] |
| src-015d | Keep it Coherent: A Meta-Analysis of the Seductive Details Effect, Narayankripa Sundararajan & Olusola O. Ade… | primary | evidence-based | 2026-12-08 | evergreen | https://doi.org/10.1007/s10648-020-09522-4 | [[What Slide Research Shows Bullets and Seductive Details]] |
| src-016 | Cognitive Load Theory, John Sweller, Paul Ayres, & Slava Kalyuga (2011) | primary | evidence-based | 2026-12-08 | evergreen | https://link.springer.com/book/10.1007/978-1-4419-8126-4 | [[Cognitive Load and Chunking]] |
| src-025 | The Non-Designer's Design Book, Robin Williams, 4th ed. (2014/2015) | primary | practitioner | 2026-12-08 | evergreen | https://www.peachpit.com/store/non-designers-design-book-the-9780133966152 | [[Design Basics Contrast, Repetition, Alignment, Proximity]] |
| src-026 | Thinking with Type: A Critical Guide for Designers, Writers, Editors, and Students, Ellen Lupton, 3rd ed. (20… | primary | practitioner | 2026-12-08 | evergreen | https://papress.com/products/thinking-with-type-3-edition | [[Typography, Color, and Layout for Projection]] |
| src-029a | Making Events Accessible: Checklist for meetings, conferences, training, and presentations, W3C Web Accessibi… | standards | evidence-based | 2026-12-08 | 2027-03-08 | https://www.w3.org/WAI/teach-advocate/accessible-presentations/ | [[Accessible Presentations]] |
| src-029b | Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation (October 5, 2023) | standards | evidence-based | 2026-12-08 | 2027-03-08 | https://www.w3.org/TR/WCAG22/ | [[Accessible Presentations]] |
| src-038 | Clear and to the Point: 8 Psychological Principles for Compelling PowerPoint Presentations, Stephen M. Kossly… | primary | evidence-based | 2026-12-08 | evergreen | https://www.stephenkosslyn.com/books | [[Audience, Forum, and Time Fit]] |
| src-049 | slide:ology: The Art and Science of Creating Great Presentations, Nancy Duarte (2008) | primary | practitioner | 2026-12-08 | evergreen | https://www.duarte.com/resources/books/slideology/ | [[Nancy Duarte - slide ology]] |
| src-050 | Beyond Bullet Points: Using PowerPoint to tell a compelling story that gets results, Cliff Atkinson, 4th ed.… | primary | practitioner | 2026-12-08 | evergreen | https://www.microsoftpressstore.com/store/beyond-bullet-points-using-powerpoint-to-tell-a-9781509305537 | [[Cliff Atkinson - Beyond Bullet Points]] |
| src-051 | Trees, Maps, and Theorems: Effective Communication for Rational Minds, Jean-luc Doumont (2009) | primary | practitioner | 2026-12-08 | evergreen | https://principiae.be/X0100.php | [[Jean-luc Doumont - Trees, Maps, and Theorems]] |
| src-052 | Say It with Presentations: How to Design and Deliver Successful Business Presentations, Gene Zelazny, 2nd ed.… | primary | practitioner | 2026-12-08 | evergreen | https://archive.org/details/sayitwithpresent00zela | [[Gene Zelazny - Say It with Presentations]] |
| src-053 | The Back of the Napkin: Solving Problems and Selling Ideas with Pictures (Expanded Edition), Dan Roam (2009) | primary | practitioner | 2026-12-08 | evergreen | https://www.penguinrandomhouse.com/books/300247/the-back-of-the-napkin-expanded-edition-by-dan-roam/9781591842699/ | [[Dan Roam - The Back of the Napkin]] |
| src-054 | Interaction of Color, Josef Albers, 50th Anniversary ed. (2013) | primary | practitioner | 2026-12-08 | evergreen | https://yalebooks.yale.edu/book/9780300179354/interaction-of-color/ | [[Josef Albers - Interaction of Color]] |
| src-055 | Research Presentation and Slide Design Guidance, Dr. Echo Rivera (Creative Research Communications) | primary | practitioner | 2026-12-08 | 2027-03-08 | https://www.echorivera.com/ | [[Echo Rivera - Research Presentation and Slide Design Guidance]] |
| src-056 | Make your PowerPoint presentations accessible to people with disabilities, Microsoft Support | vendor | practitioner | 2026-12-08 | 2027-03-08 | https://support.microsoft.com/en-us/accessibility/powerpoint/make-your-powerpoint-presentations-accessible-to-people-with-disabilities | [[Microsoft - Make Your PowerPoint Presentations Accessible]] |
| src-057 | The 10/20/30 Rule of PowerPoint (60 Second Start Up Series), Guy Kawasaki (2015; original essay 2005) | primary | folklore | 2026-12-08 | evergreen | https://www.youtube.com/watch?v=mdohST8phf4 | [[Guy Kawasaki - The 10 20 30 Rule of PowerPoint]] |

### Information design, data graphics, NN/g, and impeccable

| ID | Source | Type | Confidence | Retrieved | Refresh | URL | Concept note |
|---|---|---|---|---|---|---|---|
| src-017 | The Visual Display of Quantitative Information, Edward R. Tufte, 2nd ed. (2001) | primary | practitioner | 2026-12-08 | evergreen | https://www.edwardtufte.com/book/the-visual-display-of-quantitative-information/ | [[Data-Ink, Chartjunk, and Graphical Integrity]] |
| src-018a | Useful Junk? The Effects of Visual Embellishment on Comprehension and Memorability of Charts, Scott Bateman,… | primary | evidence-based | 2026-12-08 | evergreen | https://doi.org/10.1145/1753326.1753716 | [[The Chartjunk Debate Embellishment and Memorability]] |
| src-018b | What Makes a Visualization Memorable?, Michelle A. Borkin, Azalea A. Vo, Zoya Bylinskii, Phillip Isola, Shash… | primary | evidence-based | 2026-12-08 | evergreen | https://doi.org/10.1109/TVCG.2013.234 | [[The Chartjunk Debate Embellishment and Memorability]] |
| src-019a | Graphical Perception: Theory, Experimentation, and Application to the Development of Graphical Methods, Willi… | primary | evidence-based | 2026-12-08 | evergreen | https://doi.org/10.1080/01621459.1984.10478080 | [[Graphical Perception and Chart Choice]] |
| src-019b | Crowdsourcing Graphical Perception: Using Mechanical Turk to Assess Visualization Design, Jeffrey Heer and Mi… | primary | evidence-based | 2026-12-08 | evergreen | https://idl.uw.edu/papers/crowdsourcing-graphical-perception | [[Graphical Perception and Chart Choice]] |
| src-020 | Storytelling with Data: A Data Visualization Guide for Business Professionals, Cole Nussbaumer Knaflic (1st e… | primary | practitioner | 2026-12-08 | evergreen | https://www.wiley.com/en-us/shop/general-introductory-mathematics/storytelling-with-data-a-data-visualization-guide-for-business-professionals-p-9781119002253 | [[Data as Story Context, Focus, and the One-Point Chart]] |
| src-021 | Beautiful Evidence, Edward R. Tufte (1st ed., 2006) | primary | practitioner | 2026-12-08 | evergreen | https://www.edwardtufte.com/book/beautiful-evidence/ | [[Small Multiples, Sparklines, and High-Resolution Evidence]] |
| src-022a | The Cognitive Style of PowerPoint: Pitching Out Corrupts Within, Edward R. Tufte, 2nd ed. (2006) | primary | contested | 2026-12-08 | evergreen | https://www.edwardtufte.com/book/the-cognitive-style-of-powerpoint-pitching-out-corrupts-within-ebook/ | [[Pictures on Screens, Words on Paper Handouts and Silent Reading]] |
| src-022b | PowerPoint Does Rocket Science--and Better Techniques for Technical Reports (Presentation Advice on Handouts… | primary | contested | 2026-12-08 | 2027-03-08 | https://www.edwardtufte.com/notebook/powerpoint-does-rocket-science-and-better-techniques-for-technical-reports/ | [[Pictures on Screens, Words on Paper Handouts and Silent Reading]] |
| src-023a | Visual Hierarchy in UX: Definition, Kelley Gordon (Nielsen Norman Group, Jan 17, 2021) | primary | practitioner | 2026-12-08 | 2027-03-08 | https://www.nngroup.com/articles/visual-hierarchy-ux-definition/ | [[Visual Hierarchy, Gestalt, and Scanning]] |
| src-023b | Proximity Principle in Visual Design, Aurora Harley (Nielsen Norman Group, Aug 2, 2020) | primary | evidence-based | 2026-12-08 | 2027-03-08 | https://www.nngroup.com/articles/gestalt-proximity/ | [[Visual Hierarchy, Gestalt, and Scanning]] |
| src-023c | Similarity Principle in Visual Design, Aurora Harley (Nielsen Norman Group, Sep 6, 2020) | primary | evidence-based | 2026-12-08 | 2027-03-08 | https://www.nngroup.com/articles/gestalt-similarity/ | [[Visual Hierarchy, Gestalt, and Scanning]] |
| src-023d | F-Shaped Pattern of Reading on the Web: Misunderstood, But Still Relevant, Kara Pernice (Nielsen Norman Group… | primary | evidence-based | 2026-12-08 | 2027-03-08 | https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/ | [[Visual Hierarchy, Gestalt, and Scanning]] |
| src-023e | The Layer-Cake Pattern of Scanning Content on the Web, Kara Pernice (Nielsen Norman Group, Aug 4, 2019) | primary | evidence-based | 2026-12-08 | 2027-03-08 | https://www.nngroup.com/articles/layer-cake-pattern-scanning/ | [[Visual Hierarchy, Gestalt, and Scanning]] |
| src-024 | 10 Usability Heuristics for User Interface Design, Jakob Nielsen (Nielsen Norman Group, Apr 24, 1994; updated… | primary | evidence-based | 2026-12-08 | 2027-03-08 | https://www.nngroup.com/articles/ten-usability-heuristics/ | [[Usability Heuristics for Slides]] |
| src-027a | impeccable Design Skill v4.13.2 - Craft Floor, Paul Bakaus (2026) | primary | practitioner | 2026-12-08 | 2027-03-08 | https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/skill/reference/craft-floor.md | [[Design Restraint and Anti-Slop]] |
| src-027b | impeccable Design Skill v4.13.2 - Distill, Paul Bakaus (2026) | primary | practitioner | 2026-12-08 | 2027-03-08 | https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/skill/reference/distill.md | [[Design Restraint and Anti-Slop]] |
| src-027c | impeccable Design Skill v4.13.2 - Quieter, Paul Bakaus (2026) | primary | practitioner | 2026-12-08 | 2027-03-08 | https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/skill/reference/quieter.md | [[Design Restraint and Anti-Slop]] |
| src-027d | impeccable Design Skill v4.13.2 - Bolder, Paul Bakaus (2026) | primary | practitioner | 2026-12-08 | 2027-03-08 | https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/skill/reference/bolder.md | [[Design Restraint and Anti-Slop]] |
| src-028 | impeccable Design Skill v4.13.2 - Core Principles and Modes, Paul Bakaus (2026) | primary | practitioner | 2026-12-08 | 2027-03-08 | https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/skill/SKILL.src.md | [[Presentation Modes Persuade, Read, Experience]] |
| src-058 | Envisioning Information, Edward R. Tufte (1st ed., 1990) | primary | practitioner | 2026-12-08 | evergreen | https://www.edwardtufte.com/book/envisioning-information/ | [[Edward Tufte - Envisioning Information]] |
| src-059 | Visual Explanations: Images and Quantities, Evidence and Narrative, Edward R. Tufte (1st ed., 1997) | primary | practitioner | 2026-12-08 | evergreen | https://www.edwardtufte.com/book/visual-explanations-images-and-quantities-evidence-and-narrative/ | [[Edward Tufte - Visual Explanations]] |
| src-060 | Seeing with Fresh Eyes: Meaning, Space, Data, Truth, Edward R. Tufte (1st ed., 2020) | primary | practitioner | 2026-12-08 | evergreen | https://www.edwardtufte.com/book/seeing-with-fresh-eyes-meaning-space-data-truth/ | [[Edward Tufte - Seeing with Fresh Eyes]] |
| src-061a | The Functional Art: An Introduction to Information Graphics and Visualization, Alberto Cairo (1st ed., 2012) | primary | practitioner | 2026-12-08 | evergreen | https://www.peachpit.com/store/functional-art-an-introduction-to-information-graphics-9780321834737 | [[Alberto Cairo - The Functional Art, The Truthful Art, and How Charts Lie]] |
| src-061b | The Truthful Art: Data, Charts, and Maps for Communication, Alberto Cairo (1st ed., 2016) | primary | practitioner | 2026-12-08 | evergreen | https://www.pearson.com/en-us/subject-catalog/p/truthful-art-the-data-charts-and-maps-for-communication/P200000003080/9780133440546 | [[Alberto Cairo - The Functional Art, The Truthful Art, and How Charts Lie]] |
| src-061c | How Charts Lie: Getting Smarter about Visual Information, Alberto Cairo (1st ed., 2019) | primary | practitioner | 2026-12-08 | evergreen | https://wwnorton.com/books/9781324001560 | [[Alberto Cairo - The Functional Art, The Truthful Art, and How Charts Lie]] |
| src-062 | Good Charts, Updated and Expanded: The HBR Guide to Making Smarter, More Persuasive Data Visualizations, Scot… | primary | practitioner | 2026-12-08 | evergreen | https://store.hbr.org/product/good-charts-updated-and-expanded-the-hbr-guide-to-making-smarter-more-persuasive-data-visualizations/10637 | [[Scott Berinato - Good Charts]] |
| src-063 | Show Me the Numbers: Designing Tables and Graphs to Enlighten, Stephen Few, 2nd ed. (2012) | primary | practitioner | 2026-12-08 | evergreen | https://www.perceptualedge.com/library.php | [[Stephen Few - Show Me the Numbers]] |
| src-064 | Information Visualization: Perception for Design, Colin Ware, 4th ed. (2019/2021) | primary | evidence-based | 2026-12-08 | evergreen | https://shop.elsevier.com/books/information-visualization/ware/978-0-12-812875-6 | [[Colin Ware - Information Visualization Perception for Design]] |
| src-065 | Fundamentals of Data Visualization: A Primer on Making Informative and Compelling Figures, Claus O. Wilke (1s… | primary | practitioner | 2026-12-08 | evergreen | https://clauswilke.com/dataviz/ | [[Claus O. Wilke - Fundamentals of Data Visualization]] |
| src-066 | Visualization Analysis and Design, Tamara Munzner (1st ed., 2014) | primary | evidence-based | 2026-12-08 | evergreen | https://www.cs.ubc.ca/~tmm/vadbook/ | [[Tamara Munzner - Visualization Analysis and Design]] |
| src-067 | The Wall Street Journal Guide to Information Graphics: The Dos and Don'ts of Presenting Data, Facts, and Figu… | primary | practitioner | 2026-12-08 | evergreen | https://wwnorton.com/books/9780393347289 | [[Dona M. Wong - The Wall Street Journal Guide to Information Graphics]] |
| src-068a | Minimize Cognitive Load to Maximize Usability, Kathryn Whitenton (Nielsen Norman Group, Dec 22, 2013) | primary | evidence-based | 2026-12-08 | 2027-03-08 | https://www.nngroup.com/articles/minimize-cognitive-load/ | [[Nielsen Norman Group - Cognitive Load, Chunking, and Progressive Disclosure]] |
| src-068b | How Chunking Helps Content Processing, Kate Moran (Nielsen Norman Group, Mar 20, 2016) | primary | evidence-based | 2026-12-08 | 2027-03-08 | https://www.nngroup.com/articles/chunking/ | [[Nielsen Norman Group - Cognitive Load, Chunking, and Progressive Disclosure]] |
| src-068c | Progressive Disclosure, Jakob Nielsen (Nielsen Norman Group, Dec 3, 2006) | primary | evidence-based | 2026-12-08 | 2027-03-08 | https://www.nngroup.com/articles/progressive-disclosure/ | [[Nielsen Norman Group - Cognitive Load, Chunking, and Progressive Disclosure]] |
| src-069a | Choosing Chart Types: Consider Context, Kate Moran (Nielsen Norman Group, Jan 30, 2022) | primary | practitioner | 2026-12-08 | 2027-03-08 | https://www.nngroup.com/articles/choosing-chart-types/ | [[Nielsen Norman Group - Choosing Chart Types and Preattentive Dashboards]] |
| src-069b | Dashboards: Making Charts and Graphs Easier to Understand, Page Laubheimer (Nielsen Norman Group, Jun 18, 201… | primary | evidence-based | 2026-12-08 | 2027-03-08 | https://www.nngroup.com/articles/dashboards-preattentive/ | [[Nielsen Norman Group - Choosing Chart Types and Preattentive Dashboards]] |
| src-070a | Inverted Pyramid: Writing for Comprehension, Amy Schade (Nielsen Norman Group, Feb 11, 2018) | primary | evidence-based | 2026-12-08 | 2027-03-08 | https://www.nngroup.com/articles/inverted-pyramid/ | [[Nielsen Norman Group - Inverted Pyramid and Plain Language]] |
| src-070b | Plain Language Is for Everyone, Even Experts, Hoa Loranger (Nielsen Norman Group, Oct 8, 2017) | primary | evidence-based | 2026-12-08 | 2027-03-08 | https://www.nngroup.com/articles/plain-language-experts/ | [[Nielsen Norman Group - Inverted Pyramid and Plain Language]] |
| src-071a | 6 Rules for Persuasive Storytelling, Rachel Krause (Nielsen Norman Group, Apr 28, 2019) | primary | practitioner | 2026-12-08 | 2027-03-08 | https://www.nngroup.com/articles/persuasive-storytelling/ | [[Nielsen Norman Group - Persuasive Storytelling and Presenting Reports]] |
| src-071b | Creating Engaging Reports & Asynchronous Presentations, Rachel Krause (Nielsen Norman Group, Apr 3, 2022) | primary | practitioner | 2026-12-08 | 2027-03-08 | https://www.nngroup.com/articles/engaging-reports-presentations/ | [[Nielsen Norman Group - Persuasive Storytelling and Presenting Reports]] |
| src-072a | impeccable Design Skill v4.13.2 - Critique Method, Paul Bakaus (2026) | primary | practitioner | 2026-12-08 | 2027-03-08 | https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/skill/reference/critique.md | [[impeccable Design Skill v4.13.2 - Critique Method and Rubric]] |
| src-072b | impeccable Design Skill v4.13.2 - Critique Rubric, Paul Bakaus (2026) | primary | practitioner | 2026-12-08 | 2027-03-08 | https://github.com/pbakaus/impeccable/blob/skill-v4.13.2/skill/reference/critique-rubric.md | [[impeccable Design Skill v4.13.2 - Critique Method and Rubric]] |

### Delivery, time, and myths

| ID | Source | Type | Confidence | Retrieved | Refresh | URL | Concept note |
|---|---|---|---|---|---|---|---|
| src-030 | The Art of Public Speaking, Stephen E. Lucas (13th ed., 2020; 2023 Release with Paul Stob) | primary | evidence-based | 2026-12-08 | evergreen | https://www.mheducation.com/highered/product/the-art-of-public-speaking-lucas.html | [[Delivery Fundamentals and Audience Adaptation]] |
| src-031a | When do gestures communicate? A meta-analysis, Autumn B. Hostetter (Psychological Bulletin, 137(2), 297-315,… | primary | evidence-based | 2026-12-08 | evergreen | https://doi.org/10.1037/a0022128 | [[Voice, Gesture, and Gaze What the Evidence Says]] |
| src-031b | Thinking with Your Hands: The Surprising Science Behind How Gestures Shape Our Thoughts, Susan Goldin-Meadow… | primary | evidence-based | 2026-12-08 | evergreen | https://www.hachettebookgroup.com/titles/susan-goldin-meadow/thinking-with-your-hands/9781541600805/ | [[Voice, Gesture, and Gaze What the Evidence Says]] |
| src-031c | Charisma perception from text and speech, Andrew Rosenberg & Julia Hirschberg (Speech Communication, 51(7), 6… | primary | evidence-based | 2026-12-08 | evergreen | https://doi.org/10.1016/j.specom.2008.11.001 | [[Voice, Gesture, and Gaze What the Evidence Says]] |
| src-031d | Eye contact: A nonverbal determinant of speaker credibility, Steven A. Beebe (Speech Teacher, 23(1), 21-25, 1… | primary | evidence-based | 2026-12-08 | evergreen | https://eric.ed.gov/?id=EJ094522 | [[Voice, Gesture, and Gaze What the Evidence Says]] |
| src-031e | In the Eye of the Beholder: Eye Contact Increases Resistance to Persuasion, Frances S. Chen, Julia A. Minson,… | primary | evidence-based | 2026-12-08 | evergreen | https://www.hks.harvard.edu/publications/eye-beholder-eye-contact-increases-resistance-persuasion | [[Voice, Gesture, and Gaze What the Evidence Says]] |
| src-032a | Personal Report of Communication Apprehension (PRCA-24), James C. McCroskey (1982) | primary | evidence-based | 2026-12-08 | evergreen | http://www.jamescmccroskey.com/measures/prca24.htm | [[Speech Anxiety and Stage Confidence]] |
| src-032b | Meta-analysis of self-report data on the effectiveness of public speaking anxiety treatment techniques, Mike… | primary | evidence-based | 2026-12-08 | evergreen | https://eric.ed.gov/?id=EJ383718 | [[Speech Anxiety and Stage Confidence]] |
| src-032c | A Racing Heart, Rattling Knees, and Ruminative Thoughts: Defining, Explaining, and Treating Public Speaking A… | primary | evidence-based | 2026-12-08 | evergreen | https://eric.ed.gov/?id=EJ875338 | [[Speech Anxiety and Stage Confidence]] |
| src-033a | Presenting to Win: The Art of Telling Your Story, Jerry Weissman (FT Press / Pearson, 2003; updated 2008; 3rd… | primary | practitioner | 2026-12-08 | evergreen | https://www.informit.com/store/presenting-to-win-updated-and-expanded-edition-9780136933113 | [[Q&A Under Fire]] |
| src-033b | In the Line of Fire: How to Handle Tough Questions... When It Counts, Jerry Weissman (FT Press / Pearson, 200… | primary | practitioner | 2026-12-08 | evergreen | https://suasive.com/books/ | [[Q&A Under Fire]] |
| src-034 | TED Talks: The Official TED Guide to Public Speaking, Chris Anderson (Houghton Mifflin Harcourt / HarperColli… | primary | practitioner | 2026-12-08 | evergreen | https://www.harpercollins.com/products/ted-talks-chris-anderson | [[Rehearsal and Talk Preparation]] |
| src-035 | How to Speak, Patrick Henry Winston (MIT OpenCourseWare RES.TLL-005, January IAP 2018) | primary | practitioner | 2026-12-08 | evergreen | https://ocw.mit.edu/courses/res-tll-005-how-to-speak-january-iap-2018/ | [[Openings, Closings, and Empowerment Promises]] |
| src-036a | Three Minute Thesis (3MT) Competition Rules, The University of Queensland | official | practitioner | 2026-12-08 | 2027-03-08 | https://threeminutethesis.uq.edu.au/resources/competition-rules | [[Time Budgets, Speaking Rate, and Constrained Formats]] |
| src-036b | PechaKucha 20x20 Official Platform, Astrid Klein & Mark Dytham (2003-present) | official | practitioner | 2026-12-08 | 2027-03-08 | https://www.pechakucha.com | [[Time Budgets, Speaking Rate, and Constrained Formats]] |
| src-036c | Ignite Talks Official Format & Guidelines, Brady Forrest & Bre Pettis (2006-present) | official | practitioner | 2026-12-08 | 2027-03-08 | https://www.ignitetalks.io/ | [[Time Budgets, Speaking Rate, and Constrained Formats]] |
| src-036d | Lightning Talks, Mark Jason Dominus (YAPC 2000) | primary | practitioner | 2026-12-08 | evergreen | https://www.plover.com/~mjd/perl/lightning-talks.html | [[Time Budgets, Speaking Rate, and Constrained Formats]] |
| src-036e | Towards an integrated understanding of speaking rate in conversation, Jiahong Yuan, Mark Liberman, & Christop… | primary | evidence-based | 2026-12-08 | evergreen | https://www.isca-archive.org/interspeech_2006/yuan06_interspeech.html | [[Time Budgets, Speaking Rate, and Constrained Formats]] |
| src-037 | Confessions of a Public Speaker, Scott Berkun (O'Reilly Media, 2009; pbk. 2011) | primary | practitioner | 2026-12-08 | evergreen | https://scottberkun.com/the-books/confessions-of-a-public-speaker/ | [[Cutting a Talk When Time Is Slashed]] |
| src-042a | Inference of attitudes from nonverbal communication in two channels, Albert Mehrabian & Susan R. Ferris (Jour… | primary | folklore | 2026-12-08 | evergreen | https://doi.org/10.1037/h0024648 | [[Presentation Myths and Folklore]] |
| src-042b | Decoding of inconsistent communications, Albert Mehrabian & Morton Wiener (Journal of Personality and Social… | primary | folklore | 2026-12-08 | evergreen | https://doi.org/10.1037/h0024532 | [[Presentation Myths and Folklore]] |
| src-042c | Silent Messages, Albert Mehrabian (Wadsworth, 1971; 2nd ed., 1981) | primary | folklore | 2026-12-08 | evergreen | https://archive.org/details/silentmessages00mehr | [[Presentation Myths and Folklore]] |
| src-042d | Attention span during lectures: 8 seconds, 10 minutes, or more?, Neil A. Bradbury (Advances in Physiology Edu… | primary | evidence-based | 2026-12-08 | evergreen | https://doi.org/10.1152/advan.00109.2016 | [[Presentation Myths and Folklore]] |
| src-042e | Power Posing: Brief Nonverbal Displays Affect Neuroendocrine Levels and Risk Tolerance, Dana R. Carney, Amy J… | primary | contested | 2026-12-08 | evergreen | https://doi.org/10.1177/0956797610383437 | [[Presentation Myths and Folklore]] |
| src-042f | Assessing the Robustness of Power Posing: No Effect on Hormones and Risk Tolerance in a Large Sample of Men a… | primary | evidence-based | 2026-12-08 | evergreen | https://doi.org/10.1177/0956797614553946 | [[Presentation Myths and Folklore]] |
| src-042g | Power Posing: P-Curving the Evidence, Joseph P. Simmons & Uri Simonsohn (Psychological Science 28(5), 687-693… | primary | evidence-based | 2026-12-08 | evergreen | https://doi.org/10.1177/0956797616658563 | [[Presentation Myths and Folklore]] |
| src-042h | Does Oxytocin Increase Trust in Humans? A Critical Review of Research, Gideon Nave, Colin Camerer & Michael M… | primary | evidence-based | 2026-12-08 | evergreen | https://doi.org/10.1177/1745691615600138 | [[Presentation Myths and Folklore]] |
| src-073a | Think Faster, Talk Smarter: How to Speak Successfully When You're Put on the Spot, Matt Abrahams (Simon Eleme… | primary | practitioner | 2026-12-08 | evergreen | https://mattabrahams.com/books/ | [[Matt Abrahams - Think Faster, Talk Smarter and Speaking Up Without Freaking Out]] |
| src-073b | Speaking Up Without Freaking Out: 50 Techniques for Confident and Competent Presenting, Matt Abrahams (3rd ed… | primary | practitioner | 2026-12-08 | evergreen | https://archive.org/details/speakingupwithou0000abra_g0b1_3ed | [[Matt Abrahams - Think Faster, Talk Smarter and Speaking Up Without Freaking Out]] |
| src-074 | Steal the Show: From Speeches to Job Interviews to Deal-Closing Pitches, How to Guarantee a Standing Ovation… | primary | practitioner | 2026-12-08 | evergreen | https://www.harpercollins.com/products/steal-the-show-michael-port | [[Michael Port - Steal the Show]] |
| src-075 | How to Be Heard: Secrets for Powerful Speaking and Listening, Julian Treasure (Mango Publishing, 2017) | primary | practitioner | 2026-12-08 | evergreen | https://howtobeheardbook.com | [[Julian Treasure - How to Be Heard]] |
| src-076a | Power Cues: The Subtle Science of Leading Groups, Persuading Others, and Maximizing Your Personal Impact, Nic… | primary | contested | 2026-12-08 | evergreen | https://store.hbr.org/product/power-cues-the-subtle-science-of-leading-groups-persuading-others-and-maximizing-your-personal-impact/11710 | [[Nick Morgan - Power Cues and Give Your Speech, Change the World]] |
| src-076b | Give Your Speech, Change the World: How to Move Your Audience to Action, Nick Morgan (Harvard Business School… | primary | practitioner | 2026-12-08 | evergreen | https://archive.org/details/giveyourspeechch0000morg | [[Nick Morgan - Power Cues and Give Your Speech, Change the World]] |
| src-077 | Pathways Learning Experience, Toastmasters International | official | practitioner | 2026-12-08 | 2027-03-08 | https://www.toastmasters.org/education/pathways | [[Toastmasters International - Pathways]] |
| src-078 | Public Speaking and Influencing Men in Business, Dale Carnegie (Association Press, 1926; rev. 1937) | primary | practitioner | 2026-12-08 | evergreen | https://archive.org/details/in.ernet.dli.2015.272483 | [[Dale Carnegie - Public Speaking and Influencing Men in Business]] |
| src-079 | You've Got to Be Believed to Be Heard, Bert Decker (St. Martin's Press, 1992; 2nd ed., 2008) | primary | practitioner | 2026-12-08 | evergreen | https://archive.org/details/youvegottobebeli00deck | [[Bert Decker - You've Got to Be Believed to Be Heard]] |
| src-080 | Training from the BACK of the Room!: 65 Ways to Step Aside and Let Them Learn, Sharon L. Bowman (Pfeiffer / W… | primary | practitioner | 2026-12-08 | evergreen | https://www.wiley.com/en-us/shop/general-introductory-business-management/training-from-the-back-of-the-room!-65-ways-to-step-aside-and-let-them-learn-p-9780787996628 | [[Sharon Bowman - Training from the BACK of the Room]] |
| src-081a | TEDx Speaker Guide, TED Conferences | official | practitioner | 2026-12-08 | 2027-03-08 | https://storage.ted.com/tedx/manuals/tedx_speaker_guide.pdf | [[TED - Official Speaker Guidelines and Talk Preparation Resources]] |
| src-081b | TEDx Organizer Guide: Prepare Speakers and Program, TED Conferences | official | practitioner | 2026-12-08 | 2027-03-08 | https://www.ted.com/tedx/organizer-guide/prepare-speakers-and-program | [[TED - Official Speaker Guidelines and Talk Preparation Resources]] |

### Exemplar talks: TED and TEDx

| ID | Source | Type | Confidence | Retrieved | Refresh | URL | Concept note |
|---|---|---|---|---|---|---|---|
| src-082 | TED's secret to great public speaking, Chris Anderson, TED, 2016 | official | practitioner | 2026-12-08 | evergreen | https://www.ted.com/talks/chris_anderson_ted_s_secret_to_great_public_speaking | [[Chris Anderson - TED's Secret to Great Public Speaking (TED)]] |
| src-083 | Inside the mind of a master procrastinator, Tim Urban, TED2016, 2016 | official | practitioner | 2026-12-08 | evergreen | https://www.ted.com/talks/tim_urban_inside_the_mind_of_a_master_procrastinator | [[Tim Urban - Inside the Mind of a Master Procrastinator (TED)]] |
| src-084a | An Inconvenient Truth, Al Gore (dir. Davis Guggenheim), Paramount Classics / Participant Productions, 2006 | primary | practitioner | 2026-12-08 | evergreen | https://www.paramountmovies.com/movies/an-inconvenient-truth | [[Al Gore - An Inconvenient Truth Slideshow and TED Talks]] |
| src-084b | Averting the climate crisis, Al Gore, TED2006, 2006 | official | practitioner | 2026-12-08 | evergreen | https://www.ted.com/talks/al_gore_averting_the_climate_crisis | [[Al Gore - An Inconvenient Truth Slideshow and TED Talks]] |
| src-084c | New thinking on the climate crisis, Al Gore, TED2008, 2008 | official | practitioner | 2026-12-08 | evergreen | https://www.ted.com/talks/al_gore_new_thinking_on_the_climate_crisis | [[Al Gore - An Inconvenient Truth Slideshow and TED Talks]] |
| src-084d | The case for optimism on climate change, Al Gore, TED2016, 2016 | official | practitioner | 2026-12-08 | evergreen | https://www.ted.com/talks/al_gore_the_case_for_optimism_on_climate_change | [[Al Gore - An Inconvenient Truth Slideshow and TED Talks]] |
| src-085 | Macworld 2007 Keynote (iPhone Introduction), Steve Jobs, Apple Inc., 2007 | primary | practitioner | 2026-12-08 | evergreen | https://archive.org/details/mw2007_iphone1000_100.1 | [[Steve Jobs - iPhone Introduction Keynote (Macworld 2007)]] |
| src-086 | We need to talk about an injustice, Bryan Stevenson, TED2012, 2012 | official | practitioner | 2026-12-08 | evergreen | https://www.ted.com/talks/bryan_stevenson_we_need_to_talk_about_an_injustice | [[Bryan Stevenson - We Need to Talk About an Injustice (TED)]] |
| src-087 | The power of vulnerability, Brené Brown, TEDxHouston, 2010 | official | practitioner | 2026-12-08 | evergreen | https://www.ted.com/talks/brene_brown_the_power_of_vulnerability | [[Brene Brown - The Power of Vulnerability (TEDxHouston)]] |
| src-088 | Do schools kill creativity?, Sir Ken Robinson, TED2006, 2006 | official | practitioner | 2026-12-08 | evergreen | https://www.ted.com/talks/sir_ken_robinson_do_schools_kill_creativity | [[Ken Robinson - Do Schools Kill Creativity (TED)]] |
| src-089 | The beauty of data visualization, David McCandless, TEDGlobal 2010, 2010 | official | contested | 2026-12-08 | evergreen | https://www.ted.com/talks/david_mccandless_the_beauty_of_data_visualization | [[David McCandless - The Beauty of Data Visualization (TED, contested)]] |
| src-090 | How great leaders inspire action, Simon Sinek, TEDxPugetSound, 2009 | official | contested | 2026-12-08 | evergreen | https://www.ted.com/talks/simon_sinek_how_great_leaders_inspire_action | [[Simon Sinek - How Great Leaders Inspire Action (TEDxPugetSound, contested)]] |
| src-091 | My stroke of insight, Jill Bolte Taylor, TED2008, 2008 | official | contested | 2026-12-08 | evergreen | https://www.ted.com/talks/jill_bolte_taylor_my_stroke_of_insight | [[Jill Bolte Taylor - My Stroke of Insight (TED)]] |
| src-092 | Mosquitos, malaria and education, Bill Gates, TED2009, 2009 | official | practitioner | 2026-12-08 | evergreen | https://www.ted.com/talks/bill_gates_mosquitos_malaria_and_education | [[Bill Gates - Mosquitos, Malaria and Education (TED 2009)]] |
| src-093 | The radical promise of the multi-touch interface, Jeff Han, TED2006, 2006 | official | practitioner | 2026-12-08 | evergreen | https://www.ted.com/talks/jeff_han_the_radical_promise_of_the_multi_touch_interface | [[Jeff Han - The Radical Promise of the Multi-Touch Interface (TED 2006)]] |
| src-094 | The thrilling potential of SixthSense technology, Pranav Mistry, TEDIndia 2009, 2009 | official | practitioner | 2026-12-08 | evergreen | https://www.ted.com/talks/pranav_mistry_the_thrilling_potential_of_sixthsense_technology | [[Pranav Mistry - The Thrilling Potential of SixthSense Technology (TEDIndia 2009)]] |
| src-095 | The transformative power of classical music, Benjamin Zander, TED2008, 2008 | official | practitioner | 2026-12-08 | evergreen | https://www.ted.com/talks/benjamin_zander_the_transformative_power_of_classical_music | [[Benjamin Zander - The Transformative Power of Classical Music (TED 2008)]] |
| src-096 | Life lessons from an ad man, Rory Sutherland, TEDGlobal 2009, 2009 | official | practitioner | 2026-12-08 | evergreen | https://www.ted.com/talks/rory_sutherland_life_lessons_from_an_ad_man | [[Rory Sutherland - Life Lessons from an Ad Man (TEDGlobal 2009)]] |
| src-097 | Why city flags may be the worst-designed thing you've never noticed, Roman Mars, TED2015, 2015 | official | practitioner | 2026-12-08 | evergreen | https://www.ted.com/talks/roman_mars_why_city_flags_may_be_the_worst_designed_thing_you_ve_never_noticed | [[Roman Mars - Why City Flags May Be the Worst-Designed Thing You've Never Noticed]] |
| src-098 | The danger of a single story, Chimamanda Ngozi Adichie, TEDGlobal 2009, 2009 | official | practitioner | 2026-12-08 | evergreen | https://www.ted.com/talks/chimamanda_ngozi_adichie_the_danger_of_a_single_story | [[Chimamanda Ngozi Adichie - The Danger of a Single Story (TEDGlobal 2009)]] |
| src-099 | Designing books is no laughing matter. OK, it is., Chip Kidd, TED2012, 2012 | official | practitioner | 2026-12-08 | evergreen | https://www.ted.com/talks/chip_kidd_designing_books_is_no_laughing_matter_ok_it_is | [[Chip Kidd - Designing Books Is No Laughing Matter (TED 2012)]] |
| src-100 | The puzzle of motivation, Dan Pink, TEDGlobal 2009, 2009 | official | contested | 2026-12-08 | evergreen | https://www.ted.com/talks/dan_pink_the_puzzle_of_motivation | [[Dan Pink - The Puzzle of Motivation (TEDGlobal 2009, contested)]] |
| src-101 | The happy secret to better work, Shawn Achor, TEDxBloomington, 2011 | official | contested | 2026-12-08 | evergreen | https://www.ted.com/talks/shawn_achor_the_happy_secret_to_better_work | [[Shawn Achor - The Happy Secret to Better Work (TEDxBloomington, contested)]] |
| src-102 | 10 things you didn't know about orgasm, Mary Roach, TED2009, 2009 | official | practitioner | 2026-12-08 | evergreen | https://www.ted.com/talks/mary_roach_10_things_you_didn_t_know_about_orgasm | [[Mary Roach - 10 Things You Didn't Know About Orgasm (TED 2009)]] |
| src-103 | How to speak so that people want to listen, Julian Treasure, TEDGlobal 2013, 2013 | official | practitioner | 2026-12-08 | evergreen | https://www.ted.com/talks/julian_treasure_how_to_speak_so_that_people_want_to_listen | [[Julian Treasure - How to Speak So That People Want to Listen (TED)]] |
| src-104 | The price of shame, Monica Lewinsky, TED2015, 2015 | official | practitioner | 2026-12-08 | evergreen | https://www.ted.com/talks/monica_lewinsky_the_price_of_shame | [[Monica Lewinsky - The Price of Shame (TED 2015)]] |

### Exemplar talks: keynote, academic, technical, and ceremonial

| ID | Source | Type | Confidence | Retrieved | Refresh | URL | Concept note |
|---|---|---|---|---|---|---|---|
| src-039 | Global population growth, box by box, Hans Rosling, TED@Cannes (June 2010) | official | practitioner | 2026-12-08 | evergreen | https://www.ted.com/talks/hans_rosling_global_population_growth_box_by_box | [[Props and Live Demos on Stage]] |
| src-040 | The best stats you've ever seen, Hans Rosling, TED2006 (February 2006) | official | practitioner | 2026-12-08 | evergreen | https://www.ted.com/talks/hans_rosling_the_best_stats_you_ve_ever_seen | [[Data Storytelling on Stage]] |
| src-041a | Laws that choke creativity, Lawrence Lessig, TED2007 (March 2007) | official | practitioner | 2026-12-08 | evergreen | https://www.ted.com/talks/lawrence_lessig_laws_that_choke_creativity | [[Rapid-Fire Visual Rhythm (Lessig Method)]] |
| src-041b | The "Lessig Method" of presentation, Garr Reynolds, Presentation Zen (October 2005) | practitioner | practitioner | 2026-12-08 | evergreen | https://web.archive.org/web/20061114040143/http://www.presentationzen.com/presentationzen/2005/10/the_lessig_meth.html | [[Rapid-Fire Visual Rhythm (Lessig Method)]] |
| src-105 | Inventing on Principle, Bret Victor, CUSEC 2012 (January 20, 2012) | primary | practitioner | 2026-12-08 | evergreen | https://vimeo.com/906418692 | [[Bret Victor - Inventing on Principle (CUSEC 2012)]] |
| src-106a | The Character of Physical Law (1964 Cornell Messenger Lectures), Richard P. Feynman, M.I.T. Press (1965) | primary | practitioner | 2026-12-08 | evergreen | https://archive.org/details/characterofphysi00feyn | [[Richard Feynman - Messenger Lectures and Rogers Commission O-Ring Demonstration]] |
| src-106b | Report of the Presidential Commission on the Space Shuttle Challenger Accident, Volume IV, Part 4 (Public Hea… | official | practitioner | 2026-12-08 | evergreen | https://www.nasa.gov/history/rogersrep/v4part4.htm | [[Richard Feynman - Messenger Lectures and Rogers Commission O-Ring Demonstration]] |
| src-106c | Personal Observations on Reliability of Shuttle (Rogers Commission Report, Volume II, Appendix F), Richard P.… | primary | practitioner | 2026-12-08 | evergreen | https://www.nasa.gov/history/rogersrep/v2appf.htm | [[Richard Feynman - Messenger Lectures and Rogers Commission O-Ring Demonstration]] |
| src-107 | Internet Trends 2019, Mary Meeker, BOND Capital (Code Conference, June 11, 2019) | primary | contested | 2026-12-08 | evergreen | https://www.bondcap.com/reports/it19/ | [[Mary Meeker - Internet Trends 2019]] |
| src-108 | GTC March 2024 Keynote with NVIDIA CEO Jensen Huang, NVIDIA (SAP Center, San Jose, March 18, 2024) | official | practitioner | 2026-12-08 | evergreen | https://www.youtube.com/watch?v=Y2F8yisiS6E | [[Jensen Huang - NVIDIA GTC 2024 Keynote]] |
| src-109 | Randy Pausch's Last Lecture: Achieving Your Childhood Dreams, Randy Pausch, Carnegie Mellon University (Septe… | official | practitioner | 2026-12-08 | evergreen | https://www.youtube.com/watch?v=ji5_MqicxSo | [[Randy Pausch - The Last Lecture (Carnegie Mellon 2007)]] |
| src-110 | I Have a Dream (Freedom's Ring annotated speech archive), Martin Luther King Jr., March on Washington (August… | official | evidence-based | 2026-12-08 | evergreen | https://freedomsring.stanford.edu/?view=Speech | [[Martin Luther King Jr. - I Have a Dream (1963)]] |
| src-111 | Justice: What's The Right Thing To Do? Episode 01 "The Moral Side of Murder", Michael Sandel, Harvard Univers… | official | evidence-based | 2026-12-08 | evergreen | https://www.youtube.com/watch?v=kBdfcR-8hEY | [[Michael Sandel - Justice (Harvard)]] |
| src-112 | Simple Made Easy, Rich Hickey, Strange Loop 2011 (St. Louis, September 2011; published October 20, 2011) | official | practitioner | 2026-12-08 | evergreen | https://www.infoq.com/presentations/Simple-Made-Easy/ | [[Rich Hickey - Simple Made Easy (Strange Loop 2011)]] |
| src-113 | Wat, Gary Bernhardt, CodeMash 2012 (Sandusky, Ohio, January 12, 2012) | primary | practitioner | 2026-12-08 | evergreen | https://www.destroyallsoftware.com/talks/wat | [[Gary Bernhardt - Wat (CodeMash 2012)]] |
| src-114a | Intro to Large Language Models (1hr Talk), Andrej Karpathy, YouTube (November 2023) | primary | practitioner | 2026-12-08 | evergreen | https://www.youtube.com/watch?v=zjkBMFhNj_g | [[Andrej Karpathy - Intro to Large Language Models and Deep Dive into LLMs]] |
| src-114b | Deep Dive into LLMs like ChatGPT, Andrej Karpathy, YouTube (February 2025) | primary | practitioner | 2026-12-08 | evergreen | https://www.youtube.com/watch?v=7xTGNNLPyMI | [[Andrej Karpathy - Intro to Large Language Models and Deep Dive into LLMs]] |
| src-115 | WWDC 2023 Keynote — June 5 (Apple Vision Pro Launch), Apple (Apple Park, Cupertino, June 5, 2023) | official | practitioner | 2026-12-08 | evergreen | https://www.youtube.com/watch?v=GYkq9Rgoj8E | [[Apple - WWDC 2023 Keynote (Vision Pro)]] |
| src-116 | Steve Jobs' 2005 Stanford Commencement Address, Steve Jobs, Stanford University (June 12, 2005) | official | practitioner | 2026-12-08 | evergreen | https://www.youtube.com/watch?v=UF8uR6Z6KLc | [[Steve Jobs - Stanford Commencement Address (2005)]] |

### Market evidence

| ID | Source | Confidence | Retrieved | Refresh | URL |
|---|---|---|---|---|---|
| mkt-01 | The Chapman University Survey of American Fears: Key Findings 2026 | evidence-based | 2026-12-08 | 2027-03-08 | https://www.chapman.edu/wilkinson/research-centers/babbie-center/_files/2025/2026-Fear-Study-Key-Findings.pdf |
| mkt-02 | Dwyer & Davidson (2012) on Public Speaking vs. Fear of Death (as quoted in Cuny, 2015, ERIC EJ1329849) | evidence-based | 2026-12-08 | 2027-03-08 | https://eric.ed.gov/?id=EJ1329849 |
| mkt-03 | Toastmasters International Fact Sheet (Item TFS100, Rev. 09/2026) | practitioner | 2026-12-08 | 2027-03-08 | https://filecache.mediaroom.com/mr5smr_toastmasters/204698/download/TFS100-toastmasters-international-fact-sheet.pdf |
| mkt-04 | Duarte Academy: Communication Training for Corporate Teams & Leaders | practitioner | 2026-12-08 | 2027-03-08 | https://www.duarte.com/training/ |
| mkt-05 | TED Masterclass: TED's Official Public Speaking Course | practitioner | 2026-12-08 | 2027-03-08 | https://masterclass.ted.com/ |
| mkt-06 | Microsoft Support: Rehearse your slide show with Speaker Coach | practitioner | 2026-12-08 | 2027-03-08 | https://support.microsoft.com/en-us/powerpoint/rehearse-your-slide-show-with-speaker-coach |
| mkt-07 | Microsoft Support: Create a new presentation with Copilot in PowerPoint | practitioner | 2026-12-08 | 2027-03-08 | https://support.microsoft.com/en-us/powerpoint/copilot/create-a-new-presentation-with-copilot-in-powerpoint |
| mkt-08 | Google Workspace Updates: Introducing Nano Banana Pro in Slides, Vids, Gemini app, and NotebookLM | practitioner | 2026-12-08 | 2027-03-08 | https://workspaceupdates.googleblog.com/2025/11/workspace-nano-banana-pro.html |
| mkt-09 | Study Reveals Beautiful.ai Presentation Tools Return Over $1B in Annual Productivity Value | contested | 2026-12-08 | 2027-03-08 | https://www.beautiful.ai/blog/study-reveals-beautiful-ai-presentation-tools-return-over-1b-in-annual-productivity-value |
| mkt-10 | Presentation Habits Presenters Don't Like To Admit (Prezi & Harris Poll Survey) | contested | 2026-12-08 | 2027-03-08 | https://prezi.com/blog/presentation-habits-presenters-dont-like-to-admit/ |
| mkt-11 | Results of the 2019 Annoying PowerPoint Survey | contested | 2026-12-08 | 2027-03-08 | https://www.thinkoutsidetheslide.com/free-resources/latest-annoying-powerpoint-survey-results/ |
| mkt-12 | Absolute PowerPoint: Can a software package edit our thoughts? | folklore | 2026-12-08 | 2027-03-08 | https://www.newyorker.com/magazine/2001/05/28/absolute-powerpoint |

## Next refresh

Re-check every living document by its `refresh_due` date (2027-03-08), then write a new dated research pack. Keep this one as the historical record. Open evidence gaps live in [[Controlled evidence on minimalist vs text-rich slides for live business audience]] and the other notes in [[wiki/gaps/_index|Gaps Hub]].

## Related

- [[wiki/sources/_index|Sources Hub]]
- [[Source Manifest Guide]]
- [[Research Refresh Workflow]]
- [[Presentation Critique Flow (intake to story scoring to slide heuristics to prior|Presentation Critique Flow]]
