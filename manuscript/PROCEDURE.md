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
6. **The Chronicler's papers:** the question each Chronicler passage of the section answers, and the papers it will read. Papers and later accounts not yet in `archive/finding_aid.toml` are entered there (see "Chronicler passages" below).
7. **Open questions:** every canon gap or tension the section touches, each with a recommendation. The author decides them at G1; nothing open goes into Stage 2.

## Stage 2: scene records

The whole section is written as stubs before any prose: chapter files holding only § lines and records. A scene moved, cut or re-aimed here costs a line, not a draft.

1. **Chapter split and length.** About six chapters and 14,000 to 16,000 words a section (1.1.1 runs about 13,500).
2. **Each chapter's front matter** carries its `mode` (`pov`, `chronicler` or `mixed`) and a one-line `mode_note` saying why.
3. **Each scene's record** in the house style, plus three fields:
   - `build`: where the scene enters, its two or three concrete particulars, and where it stops (mid-motion if it can);
   - `unsaid`: the one thing the scene must never state aloud. The drafter keeps it off the page and the Stage 5 reviewer checks for leaks;
   - `weight`: `set-piece`, `scene` or `bridge`, which sets how deep Stage 3 goes.
   A Chronicler scene also gets a card in the section's `chronicler.toml`: its job, its question, the papers in play and where they disagree (see "Chronicler passages" below). `chronicler.py cards` checks it.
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

For a Chronicler scene, research also fills in the finding-aid entry of every paper its card puts in play: who made it and for whom, what it was trying to do, what it leaves out, how far to trust it, and whether it is `real`, `analogue` or `in-world`.

## Stage 4: drafting

Scenes are drafted in reading order, each continuing from the text before it, never written cold from a summary.

1. **The drafter gets:** the scene's record (with build and unsaid), the chapter's mode, the scene's particulars and fact list, the voice profile, the conventions, and the final text of the scene before it (for a section's first scene, the end of the previous section). Right before drafting, the drafter adds two things to that packet (author, 14 December 2026):
   - **first appearances:** every person and place in `present` and `mentioned`, and every place the prose will name, that is new *to the reader* (not just to the scene), each starred `*FIRST APPEARANCE*` with the one fact the prose must give the reader about them (who they are, what they are to the POV character);
   - **the entry bridge:** one sentence saying how the POV character got from the end of the previous scene to the start of this one (place, time, job, motive). If the prose does not carry it, the scene opens with it.
2. **The drafting rules:**
   - **opener rule:** a paragraph's first sentence hangs on the one before, continuing the action, referring back or starting mid-thought; it never announces what the paragraph will show and is never balanced for effect (`claude/prose-quality-pivot-findings.md`);
   - **layer rule:** the Chronicler only renders sources; sensory detail belongs to the POV scenes. A Chronicler passage is drafted from its packet (`chronicler.py packet`), as the continuation of the text before;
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
4. **Chronicler referee:** `chronicler.py audit` over the section, and a fresh-context referee who answers the seven questions of `style/chronicler_craft.md` (section 6) with the card and the finding-aid entries in hand. The audit is material for the referee, never a gate.
5. **Fresh-context review** (root `AGENTS.md`), Pass A and Pass B as in Stage 4 over the whole section before G4. Pass A: a separate reviewer gets only the blind packet, meaning the prose, the canon passages it rests on, the rules and the unsaid lines, never the drafting notes. It covers consistency (dates, identities, knowledge, protected mysteries), literary effect (agency, motive, conflict, viewpoint, clarity) and leaks of the unsaid. Every check returns verbatim quotes with a proposed cut or change, or says it searched and found nothing.
6. **One consolidated fix list,** applied; the scripts run again.

## Stage 6: the lock

1. **G4:** the author reads the reader edition (`outline.py render --edition reader --section <slug>`) in a Claude Doc (Stage 4, item 7), records in a second tab, and gives decisions in one sheet: accept, reject or change, point by point. The aim is one round of fixes, two at most.
2. **The lock:** `locked` in each chapter's front matter, the log in `notes.md`.
3. **Canon follows the chapter, above a threshold.** A canon amendment is filed only when the section introduces a fact, date, name or object that later sections must honor, as one amendment for the section, approved with the lock. Particulars local to one scene stay in the manuscript and `notes.md`.

## Chronicler passages

Adopted on [date, at the author's decision]; it replaces v4.1 of 18 December 2026. The Chronicler works as a historian: the research is done before the prose and is kept where the whole book can see it. The method, with its sources in Zachary M. Schrag's *Princeton Guide to Historical Research* and its examples from the locked chapters, is in `style/chronicler_craft.md`.

1. **The finding aid** (`archive/finding_aid.toml`) holds every paper the Chronicler reads, once for the book: its maker, audience, agenda, what it says and leaves out, how far he trusts it, where he reads it, its standing (`real`, `analogue`, `in-world`) and any wording already printed. It also holds the silences, the questions no paper settles. `chronicler.py catalog` checks it and maps every scene's `cites` to it.
2. **The card** (Stage 2, filled at Stage 3): one per Chronicler scene in the section's `chronicler.toml`, holding its job, its question, the lens that found the question, the foil, the papers in play (about one per 110 words of target) and in the background, where they disagree, where the words linger, what cannot be known, what the POV scenes already show, and where it stops.
3. **The packet** (Stage 4): `chronicler.py packet <section> <scene>` gives the drafter the record, the card, the papers in full, the fences, the text the reader has just read, the scene after, the method and one or two locked exemplars. The passage is written as the continuation of that text. Each paragraph's first sentence hangs on the one before.
4. **The referee** (Stage 5): see Stage 5, item 4. Prose is judged by the author's blind ear (`claude/prose-quality-pivot-findings.md`), not by counts.
5. **After the draft:** the scene's `cites` is updated, and every new paper, and the wording of every new quotation from an in-world or analogue paper, goes into the finding aid.
