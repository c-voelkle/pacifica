# How a section is built

The procedure for every section of the trilogy (author, 13 December 2026, 22:32), first used for 1.1.2. It exists because 1.1.1 reached quality late: scenes went through 8 to 11 drafts, and 13 more revisions followed its first lock, almost all from a decision or a fact settled after prose existed. Each stage below settles one of those before the prose. `manuscript/AGENTS.md` holds the drafting rules this file refers to.

Six stages and four gates. At a gate the author decides the stage before it, so a change of mind never reaches back further than one stage. Between gates, everything is checked by script and reviewed before it reaches the author.

| Stage | Output | Gate |
|---|---|---|
| 1. The brief | `<section folder>/brief.md` | G1: the author reads the brief and decides its open questions |
| 2. Scene records | chapter files in stubs | G2: the author approves, cuts or moves scenes |
| 3. Research | `<section folder>/research.md`, pins in `whereabouts.toml` | none, unless a canon conflict needs the author |
| 4. Drafting | prose, chapter by chapter | G3: the author reads chapter 1 before the rest is drafted |
| 5. Checks and review | one consolidated fix list, applied | none |
| 6. The lock | `locked` in the chapters, `notes.md`, any canon amendment | G4: the author reads the whole section |

The author reads at each gate in a review doc generated from the repository; at G4 the scene records sit in a second tab.

## Stage 1: the brief

`brief.md` governs canon, cast, voices and conventions for the section. It stays lean: citations with one-line summaries, not quoted passages, so that G1 is a short read. It holds:

1. **Canon** for the section's span, cited by line (`L224 ("...")`) or CR section: the master storyline and every CR and amendment the section rests on.
2. **The cast:** everyone who can appear, with registry ID, age in each year, whereabouts canon already fixes, and who must stay off the page.
3. **The handover** from the previous section: open threads due here (`outline.py threads`), what the POV characters know and carry.
4. **Voices and layers:** the profiles in `style/voices/`, and the layer rules (the Chronicler renders only what a source gives him; sensory detail lives in POV scenes).
5. **Conventions:** US spelling, the house names, and the names this section needs settled once.
6. **The Chronicler thread:** the section's historical research question, the non-overlapping sub-question each Chronicler passage answers, and its rotation plan for dialectics and scale anchors (see "Chronicler passages (v4.1)" below).
7. **Open questions:** every canon gap or tension the section touches, each with a recommendation. The author decides them at G1; nothing open goes into Stage 2.

## Stage 2: scene records

The whole section is written as stubs before any prose: chapter files holding only § lines and records. A scene moved, cut or re-aimed here costs a line, not a draft.

1. **Chapter split and length.** About six chapters and 14,000 to 16,000 words a section (1.1.1 runs about 13,500).
2. **Each chapter's front matter** carries its `mode` (`pov`, `chronicler` or `mixed`) and a one-line `mode_note` saying why.
3. **Each scene's record** in the house style, plus three fields:
   - `build`: where the scene enters, its two or three concrete particulars, and where it stops (mid-motion if it can);
   - `unsaid`: the one thing the scene must never state aloud. The drafter keeps it off the page and the Stage 5 reviewer checks for leaks;
   - `weight`: `set-piece`, `scene` or `bridge`, which sets how deep Stage 3 goes.
   Chronicler scenes (`layer: chronicler`) are designed as short historical essays answering a research question rather than compressed synopses; alongside their standard scene record, each carries a v4.1 Chronicler design sheet (held in `brief.md` / `research.md` and the Stage 4 drafting packet so `outline.py check` stays clean).
4. **Machine checks:** `outline.py check` (it warns on a stub without `build`, `unsaid` or `weight`, and a chapter in stubs without `mode`), the spine measure in `report`, `prune`, `threads`.
5. **A fresh-context outline review** by a separate reviewer: canon consistency, whether every scene turns something, repeated reveals, POV balance.
6. **G2.** If the last chapter runs long, the Chronicler compresses it; a section's boundaries do not move without the author.

## Stage 3: research

`research.md` governs historical particulars and whereabouts, as the brief governs canon. For every scene:

1. **Whereabouts:** for each historical person in `present`, where history and canon put them on the scene's dates. Every constraint goes into `whereabouts.toml` with its source (`manuscript/AGENTS.md`, "Where people are").
2. **A particulars sheet, scaled to weight:** ten to fifteen sourced details for a set piece, three or four for a bridge; each with source and page.
3. **A fact list:** every date, number, distance and name the scene will state, checked against the sheet.
4. **Canon conflicts,** listed with a recommendation; the author decides them on one short sheet before drafting, if any arise.

`research.md` is a **pantry, not a checklist**: the drafter takes what a scene needs and leaves the rest on the shelf.

## Stage 4: drafting

Scenes are drafted in reading order, each continuing from the text before it, never written cold from a summary.

1. **The drafter gets:** the scene's record (with build and unsaid), the chapter's mode, the scene's particulars and fact list, the voice profile, the conventions, and the final text of the scene before it (for a section's first scene, the end of the previous section). Right before drafting, the drafter adds two things to that packet (author, 14 December 2026):
   - **first appearances:** every person and place in `present` and `mentioned`, and every place the prose will name, that is new *to the reader* (not just to the scene), each starred `*FIRST APPEARANCE*` with the one fact the prose must give the reader about them (who they are, what they are to the POV character);
   - **the entry bridge:** one sentence saying how the POV character got from the end of the previous scene to the start of this one (place, time, job, motive). If the prose does not carry it, the scene opens with it.
2. **The drafting rules:**
   - **opener rule:** a paragraph's first sentence hangs on the one before, continuing the action, referring back or starting mid-thought; it never announces what the paragraph will show and is never balanced for effect (`claude/prose-quality-pivot-findings.md`);
   - **layer rule:** the Chronicler only renders sources; sensory detail belongs to the POV scenes. Chronicler passages follow the v4.1 design sheet and craft rules below;
   - **pantry rule:** two to four particulars that do work in the scene, the rest left on the shelf; nothing invented that the research could have supplied;
   - **unsaid rule:** the record's unsaid line stays unsaid. Characters' own idiom may stand inside the narration;
   - **target band:** a scene's `target` is soft, ±20%. Never cut a first-mention introduction, a POV anchor or a geographic transition to hit a target; a scene that must run past +20% to keep them is flagged to the author, not cut.
3. **After each scene:** `outline.py check`, `voice_check.py`, and `tools/prose_audit.py openers` (each opener beside the sentence before it, judged by eye, never a gate); then one revision pass by the drafter. **After each chapter** (author, 14 December 2026), the tic reports run cumulatively over every chapter drafted so far, not only at Stage 5: `tools/prose_audit.py tics`, and the author's `tools/lint_book_tics.py` over the section's drafted chapter files (`python3 tools/lint_book_tics.py --layer pov <files>`). A phrase, simile or opener that recurs across chapters is cut before the next chapter is drafted.
4. **Two reviews before the author reads a chapter** (author, 14 December 2026), each by a separate reviewer in a fresh context:
   - **Pass A, canon and craft:** the Stage 5 fresh-context review (blind packet: the prose, the canon it rests on, the rules, the unsaid lines; never the drafting notes).
   - **Pass B, the blind reader:** the reviewer gets only the reader edition of the book so far and of the new chapter (`tools/blind_packet.py <chapter>`): no brief, no canon, no records, no research. Above about 60,000 words of text so far, the previous and current sections in full plus a name index for the rest. Its mandate, in six points, with verbatim quotes and a proposed fix for each finding, or a statement that it searched and found nothing:
     1. **cold-drop names:** any person or place the book has never explained (a hard finding), and any it explained so long ago that a reader may need a reminder (a soft finding, with the chapter and gloss);
     2. **POV knowledge leaks and head-hopping:** any name, fact or trait the POV character uses before he has seen or heard it on the page, and any memory, thought or feeling of a non-POV character reported beyond what the POV character could see or hear;
     3. **POV anchor, pronouns and naming:** whose point of view it is must be unmistakable in the first paragraph, no "he" or "him" may be ambiguous, and the narration never calls Elias "the boy" after Paso del Norte (dialogue may);
     4. **geography and motive gaps:** any unbridged leap in place, job, travel route or reason;
     5. **local echoes and clunky dialogue:** a detail repeated within a page, a repeated formula, a line no one would say;
     6. **contradictions with the text so far:** any fact, date, age, number, place, object, relationship or trait that does not square with an earlier chapter, both passages quoted.
   The prompt is `manuscript/review/blind-reader.md`. Both passes' findings go into one fix list, applied before the author reads.
5. **G3** after the first chapter only: the early check on voice, mode and register, and the live test of the method. The author's notes apply to every chapter still to come.
6. The remaining chapters follow in order, each continuing from the last approved text, each through Pass A and Pass B before the author sees it.
7. **The author reads in a Claude Doc** (author, 14 December 2026). Each chapter goes to him as a Claude Doc holding its reader edition (title: `Pacifica <section> · Chapter <N> · <title> (r<X>)`), so he can comment inline as he reads. When he says he is done, the drafter lists every comment thread on the doc (`query` of utterances under its body), applies them in one revision, replies in each thread with what was changed or why not, and records the doc's link and the round in `notes.md`. A new revision goes into a new doc; the old one keeps its comments as the record of that round.

## Stage 5: checks and review

1. **Scripts:** `outline.py check`, `voice_check.py` per section, `lint_canon.py`; a hygiene pass for mechanical tells (dashes, dated words) where a tool for it is at hand, never a gate.
2. **Cross-section tics:** `tools/prose_audit.py tics` over every drafted section so far, for house formulas that only show across sections (the watch words in `style/tics.toml`, repeated four-word phrases, the short closing sentences). A new formula found here goes into `tics.toml`.
3. **Fact audit:** every checkable statement in the prose (dates, numbers, places, objects, who was where) is traced to `research.md` or canon; anything untraced is sourced or cut.
4. **Chronicler audit (v4.1):** every Chronicler passage passes the reverse-outline test, `was`/`were` ceiling, consecutive participial-opener check, word-budget proportionality check, and scale-anchor/dialectic rotation check (below).
5. **Fresh-context review** (root `AGENTS.md`), Pass A and Pass B as in Stage 4 over the whole section before G4. Pass A: a separate reviewer gets only the blind packet, meaning the prose, the canon passages it rests on, the rules and the unsaid lines, never the drafting notes. It covers consistency (dates, identities, knowledge, protected mysteries), literary effect (agency, motive, conflict, viewpoint, clarity) and leaks of the unsaid. Every check returns verbatim quotes with a proposed cut or change, or says it searched and found nothing.
6. **One consolidated fix list,** applied; the scripts run again.

## Stage 6: the lock

1. **G4:** the author reads the reader edition (`outline.py render --edition reader --section <slug>`) in a Claude Doc (Stage 4, item 7), records in a second tab, and gives decisions in one sheet: accept, reject or change, point by point. The aim is one round of fixes, two at most.
2. **The lock:** `locked` in each chapter's front matter, the log in `notes.md`.
3. **Canon follows the chapter, above a threshold.** A canon amendment is filed only when the section introduces a fact, date, name or object that later sections must honor, as one amendment for the section, approved with the lock. Particulars local to one scene stay in the manuscript and `notes.md`.

## Chronicler passages (v4.1)

Chronicler passages are historical essays in miniature, modeled on Henry Adams (*History of the United States*) and disciplined by archival method (adopted 18 December 2026 after blind pilots on `16-sutters-fort.md` and `17-the-coupon.md`). They are never built as chronological fact jugs stuffed from a POV-style synopsis. Each passage answers one specific historical question that serves its section's thread and the book's thesis.

### 1. The Chronicler design sheet (Stages 1–3)

Before drafting any Chronicler passage, settle these fields in plain concrete English (never abstract academic jargon, which leaks into prose):

- **`thread`:** the section's overarching research question and this passage's slot (`n` of `total`).
- **`dialectic`:** one analytical tension, rotated across bridges with no consecutive repeat — `opposing_forces` | `internal_contradictions` | `competing_priorities` | `determining_factors` | `hidden_meanings` | `before_and_after`.
- **`question`:** one interpretive *why* or *how* question about human choices.
- **`plausible_foil`:** what a contemporary actor or naive reader would expect instead. Holds implicit dramatic tension; never stated as a strawman or `[S18]` scholarly-debate cliché.
- **`answer`:** the hidden causal spine balancing human agency against impersonal constraints. Enacted through prose and juxtaposed evidence; never announced as an explicit thesis or verdict.
- **`already_dramatized`:** explicit list of facts already shown (or reserved) in adjacent POV scenes, evicted from the bridge to protect its fact budget.
- **`causal_chain`:** 3–4 active-voice causal claims (one per paragraph), never noun topic bins.
- **`evidence`:** at most **4 load-bearing documentary anchors** (~100–150 words of breathing room each). Tag each `[workaday | public | private]`, note what the text is *doing* (audience and agenda), and identify which document collides with it.
- **`scale_anchor`:** one source-grounded concrete anchor, rotated with no consecutive repeat — `artifact` | `ledger` (figures always paired with a contemporary comparator) | `distance` | `lexical` | `roll` (contextualized headcount) | `absence`. Physical Thalassia Archive furniture (shelves, desks, boxes, walls) is capped at **at most 1 in every 3–4 bridges**.
- **`epistemic_limit`**, **`unsaid`**, and **`stops_on`:** the hard `CR-108-R1` fence (no mind-reading, no unsourced sensory color, no timeline bleed past the scene's date span), what remains unstated, and the concrete documentary beat where the passage stops one beat before explaining its own meaning.

### 2. Chronicler craft and audit gates (Stages 4–5)

Every Chronicler passage must clear both the `chronicler.toml` voice bands and these six craft checks:

1. **Voice bands (`chronicler.toml`):** mean sentence length `21–26` words; `>40w` sentences `12–15%` (never opening a paragraph, never back-to-back, at most 2 per paragraph); `<8w` sentences `6–14%`; `0` semicolons; `0` em dashes or double hyphens; `which` ≤ `5/1k`; US spelling.
2. **Reverse-outline test:** read the first sentence of each paragraph alone in sequence. Together they must form a continuous, active-voice causal argument with **zero bare date/place openers** (no `"In spring 1849…"`, no `"At Las Mariposas…"`) and **zero direct quotations inside topic sentences**.
3. **People as subjects and `was`/`were` ceiling:** people (or concrete institutions made of people) carry the main grammatical verbs. Keep `was`/`were` at **≤ 1 per 80 words** (target ≤ 1 per 100 words).
4. **Syntactic variety:** no consecutive paragraphs may open Sentence 2 with a front-loaded `-ing` participial phrase.
5. **Hide the scaffolding and dress in black:** zero argument-signposting (`Proof survives`, `appears when one sets`, `demonstrates`, `underscores`, `illustrates`, `reveals`, `[S18]` tells) and zero schema-jargon echoes (`bargain`, `statutory divide`, `fiscal instrument`). Ration `"I"` to 0–1 quiet appearance; never use `"we"`.
6. **Proportionality, alchemy, and stopping early:** the decisive causal turn gets the largest share of the word budget; turn dry paper into documented human action strictly within `CR-108-R1`, keeping quotations rare and sharp; stop one beat before moralizing or glossing the irony.
