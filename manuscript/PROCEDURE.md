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
6. **The Chronicler's questions** (layer 1 of "Chronicler passages" below): one line per Chronicler passage, its job, its question and what a reader would expect instead. The author decides them at G1 with the rest of the brief.
7. **Open questions:** every canon gap or tension the section touches, each with a recommendation. The author decides them at G1; nothing open goes into Stage 2.
8. **The live question** (author, 30 December 2026; tried in 1.2.3 and kept, 23:26). Each section carries one consequential, external live question from its first chapter to its last. The brief states it in a sentence, and says what turns on the answer, whichever way it falls. Every chapter ends on something that pulls. No scene is tied to the question by force; at most half may close their own. The brief gives one line per scene: what the scene does to the question, and what is still open when it ends. The author decides it at G1. It is there to make the chapters work, and readers need not be able to name it: what they carry may be the personal undertow beneath it (the pull test, Stage 5, item 5). *Why:* 1.2.2 was first drafted as nine scenes that each opened a problem and solved it, and read as nine short stories. The first two questions proposed for 1.2.3 had nothing turning on them.

## Stage 2: scene records

The whole section is written as stubs before any prose: chapter files holding only § lines and records. A scene moved, cut or re-aimed here costs a line, not a draft.

1. **Chapter split and length.** About six chapters and 14,000 to 16,000 words a section (1.1.1 runs about 13,500).
2. **Each chapter's front matter** carries its `mode` (`pov`, `chronicler` or `mixed`) and a one-line `mode_note` saying why.
3. **Each scene's record** in the house style, plus three fields:
   - `build`: where the scene enters, its two or three concrete particulars, and where it stops (mid-motion if it can), and (Stage 1, item 8) whether the scene closes its own question or leaves it open. The entry is named as a first moment: a voice, an act, an object in a hand, something odd ("Enters on the wax", "Enters on the sergeant's report sheet"), never as a state already under way relative to the POV character's arrival ("already loud", "the agent already in the room", "after it is over"), which drafts into the establishing shot the author reads as AI (author, 18 December 2026);
   - `unsaid`: the one thing the scene must never state aloud. The drafter keeps it off the page and the Stage 5 reviewer checks for leaks;
   - `weight`: `set-piece`, `scene` or `bridge`, which sets how deep Stage 3 goes.
   A Chronicler scene also gets a card in the section's `chronicler.toml`, and its record (layer 2): the papers it will read, entered in the finding aid with who made them and for whom, what they say and leave out, and where they survive. For the Chronicler this research comes before G2, because the record is his stub. `chronicler.py cards` checks the cards; `chronicler.py sheet <section>` renders the record sheet, which a referee checks as an archive before the author reads it.
4. **Machine checks:** `outline.py check` (it warns on a stub without `build`, `unsaid` or `weight`, and a chapter in stubs without `mode`), the spine measure in `report`, `prune`, `threads`.
5. **A fresh-context outline review** by a separate reviewer: canon consistency, whether every scene turns something, repeated reveals, POV balance.
6. **G2.** If the last chapter runs long, the Chronicler compresses it; a section's boundaries do not move without the author. The author reads the Chronicler's record sheet in a Claude Doc beside the stubs and decides it: which papers exist, what the in-world ones say in their printed words, where they are held.

## Stage 3: research

`research.md` governs historical particulars and whereabouts, as the brief governs canon. For every scene:

1. **Whereabouts:** for each historical person in `present`, where history and canon put them on the scene's dates. Every constraint goes into `whereabouts.toml` with its source (`manuscript/AGENTS.md`, "Where people are").
2. **A particulars sheet, scaled to weight:** ten to fifteen sourced details for a set piece, three or four for a bridge; each with source and page.
3. **A fact list:** every date, number, distance and name the scene will state, checked against the sheet.
4. **Canon conflicts,** listed with a recommendation; the author decides them on one short sheet before drafting, if any arise.

`research.md` is a **pantry, not a checklist**: the drafter takes what a scene needs and leaves the rest on the shelf.

For a Chronicler scene, Stage 3 is the reading (layer 3): how each paper of the approved record is read for its agenda, where the papers collide, where the words linger, what he will not conclude, and where he stops. It goes on the card. A referee checks it for the errors Schrag names: what came first taken as the cause, a single cause, witnesses chosen to agree, the losing side denied its reasons.

## Stage 4: drafting

Scenes are drafted in reading order, each continuing from the text before it, never written cold from a summary.

1. **The drafter gets:** the scene's record (with build and unsaid), the chapter's mode, the scene's particulars and fact list, the voice profile, the conventions, and the final text of the scene before it (for a section's first scene, the end of the previous section). Right before drafting, the drafter adds two things to that packet (author, 14 December 2026):
   - **first appearances:** every person and place in `present` and `mentioned`, and every place the prose will name, that is new *to the reader* (not just to the scene), each starred `*FIRST APPEARANCE*` with the one fact the prose must give the reader about them (who they are, what they are to the POV character);
   - **the entry bridge:** one sentence saying how the POV character got from the end of the previous scene to the start of this one (place, time, job, motive). The prose carries it in the second or third sentence or a few lines in, or leaves it to be inferred; it never opens the scene, and never rides in the first sentence as a clause timed against his arrival (author, 18 December 2026).
2. **The drafting rules:**
   - **opener rule:** a paragraph's first sentence hangs on the one before, continuing the action, referring back or starting mid-thought; it never announces what the paragraph will show and is never balanced for effect (`claude/prose-quality-pivot-findings.md`);
   - **scene-opener rule** (author, 18 December 2026): a scene's first sentence has no paragraph before it to hang on, so it starts inside a moment: a voice (a line of dialogue, or the crowd's or a character's own words in the narration), an act under way, an object in a hand, something odd. It never sets up a whole situation and times it against the POV character's arrival ("X was already Y before/by the time Elias Z"), and never states what the scene is about. Good: "Elias talked in his sleep that winter, and it was always Spanish." "There was a man in the plaza at Chihuahua buying hair." "'How many wagons?' Castro said." This is a principle judged by ear, not a pattern to ban: its disguises (the same establishing shot reworded) fail it too;
   - **layer rule:** the Chronicler only renders sources; sensory detail belongs to the POV scenes. A Chronicler passage is drafted from its packet (`chronicler.py packet`), as the continuation of the text before;
   - **walk-on rule** (author, 18 December 2026, 14:58): characters on the page have physical attributes, and each is specific and distinct, not shared over and over with other characters (three men "narrow", four "big"); the introduction's shape varies, not "He was a stout, square man near forty" for every newcomer in a chapter. Before drafting, the stub's `present` gives each walk-on its distinguishing particular in parentheses, physical or not (`Abner Stebbins who moves the resolution (two finger joints gone)`), and `outline.py walkons` shows every particular already used; `outline.py check` refuses one that shares a distinctive word with another walk-on's. The prose is held to it by `tools/lint_walkons.py` (the same physique word on at most two characters a section, the "He was a … man" shape and a rounded age once a chapter; caps in `style/walkons.toml`);
   - **pantry rule:** two to four particulars that do work in the scene, the rest left on the shelf; nothing invented that the research could have supplied;
   - **unsaid rule:** the record's unsaid line stays unsaid. Characters' own idiom may stand inside the narration;
   - **target band:** a scene's `target` is soft, ±20%. Never cut a first-mention introduction, a POV anchor or a geographic transition to hit a target; a scene that must run past +20% to keep them is flagged to the author, not cut.
3. **After each scene:** `outline.py check`, `voice_check.py`, and `tools/prose_audit.py openers` (each opener beside the sentence before it, judged by eye, never a gate; the scene's first sentence is read aloud beside the first sentences of the section's earlier scenes); then one revision pass by the drafter. **After each chapter** (author, 14 December 2026), the tic reports run cumulatively over every chapter drafted so far, not only at Stage 5: `tools/prose_audit.py tics`, the author's `tools/lint_book_tics.py` over the section's drafted chapter files (`python3 tools/lint_book_tics.py --layer pov <files>`), and `tools/lint_walkons.py --section <slug>`, which fails a chapter over the walk-on caps. A phrase, simile or opener that recurs across chapters is cut before the next chapter is drafted.
4. **Two reviews before the author reads a chapter** (author, 14 December 2026), each by a separate reviewer in a fresh context:
   - **Pass A, canon and craft:** the Stage 5 fresh-context review (blind packet: the prose, the canon it rests on, the rules, the unsaid lines; never the drafting notes). It quotes every scene's first sentence and judges it against the scene-opener rule, and every walk-on's introduction against the walk-on rule (distinct, and not one shape repeated).
   - **Pass B, two blind readers** (author, 22 December 2026, replacing the single reader and its 60,000-word limit): each in its own fresh context, each given only reader-edition prose and the reader memory in `manuscript/review/memory/` (summaries of locked sections, and the ledger, written from locked reader-edition prose only), never a brief, canon, record, research or note. Every finding comes with a verbatim quote and a proposed fix, or the reviewer says it searched and found nothing.
     - **B1, continuity and craft** (`tools/blind_packet.py <chapter> --mode continuity`): the summaries of every earlier section, the ledger (people, places, objects and promises, who knows what), the previous section and the current section so far in full, up to four earlier scenes recalled verbatim (the scenes that planted the threads the chapter pays off, then those that share its rarer people), and the chapter. About 25,000 words. It reports cold-drop names never explained, POV knowledge leaks and head-hopping (against the ledger's who-knows-what table), pronouns and the POV anchor, geography and motive gaps, local echoes and clunky dialogue, and contradictions with any earlier page, both passages quoted.
     - **B2, the natural-memory reader** (`--mode reader`): the summaries, the last four chapters (with any interchapter among them or just before), and the chapter; no ledger and no recalled scenes, so that it forgets what a reader forgets. About 15,000 words. It reports names explained so long ago that a reader needs a reminder, geography and motive leaps, what each scene left unsaid as the reader inferred it (the drafter compares the answer with the record's `unsaid` line: landed, leaked or vanished), whose POV each scene is within three sentences, staging or cadence that repeats an earlier chapter, and where the chapter landed or went dead.
     - **Mechanical checks are off the readers:** "the boy" for Elias after 1841 is `tools/prose_audit.py naming`, read by the drafter after each chapter.
   The prompts are in `manuscript/review/blind-reader.md`. All three reviews' findings go into one fix list, applied before the author reads.
5. **G3** after the first chapter only: the early check on voice, mode and register, and the live test of the method. The author's notes apply to every chapter still to come.
6. The remaining chapters follow in order, each continuing from the last approved text, each through Pass A, B1 and B2 before the author sees it.
7. **The author reads in a Claude Doc** (author, 14 December 2026). Each chapter goes to him as a Claude Doc holding its reader edition (title: `Pacifica <section> · Chapter <N> · <title> (r<X>)`), so he can comment inline as he reads. When he says he is done, the drafter lists every comment thread on the doc (`query` of utterances under its body), applies them in one revision, replies in each thread with what was changed or why not, and records the doc's link and the round in `notes.md`. A new revision goes into a new doc; the old one keeps its comments as the record of that round.

## Stage 5: checks and review

1. **Scripts:** `outline.py check`, `voice_check.py` per section, `lint_canon.py`; a hygiene pass for mechanical tells (dashes, dated words) where a tool for it is at hand, never a gate.
2. **Cross-section tics:** `tools/prose_audit.py tics` over every drafted section so far, for house formulas that only show across sections (the watch words in `style/tics.toml`, repeated four-word phrases, the short closing sentences). A new formula found here goes into `tics.toml`.
3. **Fact audit:** every checkable statement in the prose (dates, numbers, places, objects, who was where) is traced to `research.md` or canon; anything untraced is sourced or cut.
4. **Chronicler referee:** `chronicler.py audit` over the section, and a fresh-context referee who answers the seven questions of `style/chronicler_craft.md` (section 6) with the card and the finding-aid entries in hand. The audit is material for the referee, never a gate.
5. **Fresh-context review** (root `AGENTS.md`), Pass A as in Stage 4 over the whole section before G4, and Pass B2 over the whole section in one packet (`tools/blind_packet.py --section <slug>`: the summaries of everything before it, and the section in full), for the pacing, the contrast of the section's voices, and how the section lands into the interchapters after it. Pass A: a separate reviewer gets only the blind packet, meaning the prose, the canon passages it rests on, the rules and the unsaid lines, never the drafting notes. It covers consistency (dates, identities, knowledge, protected mysteries), literary effect (agency, motive, conflict, viewpoint, clarity) and leaks of the unsaid. Every check returns verbatim quotes with a proposed cut or change, or says it searched and found nothing.
   **The pull test** (author, 30 December 2026, 23:26): two fresh readers get the reader memory, the pages just before, and the section one chapter at a time. After each chapter, before they open the next, they give its pull from 0 to 10, say in a sentence what they most want to find out, and name anything that a character is keeping back. It is passed when no chapter's end is under 6 and the readers name an active, unresolved question, whether that is the external spine or the personal undertow. What they carried is recorded in `notes.md`.
6. **One consolidated fix list,** applied; the scripts run again.

## Stage 6: the lock

1. **G4:** the author also reads the section's Chronicler passages alone, in order (`chronicler.py thread <section>`), and at a movement's last section the whole movement's (`chronicler.py thread 1.1`). The author reads the reader edition (`outline.py render --edition reader --section <slug>`) in a Claude Doc (Stage 4, item 7), records in a second tab, and gives decisions in one sheet: accept, reject or change, point by point. The aim is one round of fixes, two at most.
2. **The lock:** `locked` in each chapter's front matter, the log in `notes.md`.
   - **The reader memory follows the lock** (author, 22 December 2026): the drafter writes the section's summary (`manuscript/review/memory/digest/<section folder>.md`, about 400 to 800 words, chapter by chapter, what happened on the page) and extends `manuscript/review/memory/ledger.md` (people, places and institutions, objects and promises, who knows what; its `through:` line), both from the locked reader edition only, and the author reads them once. They are frozen with the section and change only when a locked chapter changes. `blind_packet.py` stops when a section it must summarise has no summary.
3. **The Chronicler's papers follow the chapter.** The papers the locked chapters cite, and their printed wording, are canon from the lock: their finding-aid entries change only by amendment.
4. **Canon follows the chapter, above a threshold.** A canon amendment is filed only when the section introduces a fact, date, name or object that later sections must honor, as one amendment for the section, approved with the lock. Particulars local to one scene stay in the manuscript and `notes.md`.

## Chronicler passages

Adopted on [date, at the author's decision]; it replaces v4.1 of 18 December 2026. The Chronicler works as a historian, and his passages are built in layers on the section's gates, as the POV scenes are: the question, then the record, then the reading, then the draft, then the whole. His papers are canon once printed, so they are settled before the prose, as any fact is. The method, with its sources in Zachary M. Schrag's *Princeton Guide to Historical Research* and its examples from the locked chapters, is in `style/chronicler_craft.md`.

| Layer | Stage, gate | What is settled | Tool |
|---|---|---|---|
| 1. The question | Stage 1, G1 | job, question, foil, one line each | the brief |
| 2. The record | Stage 2, G2 | the papers: who made them, for whom, what they say and leave out, where they survive; in-world wording | `cards`, `sheet`, the finding aid |
| 3. The reading | Stage 3 | how each paper is read, the collision, the limit, where he stops | the card |
| 4. The draft | Stage 4, G3 | two drafts, the record and then the telling; two blind readers before the author reads | `packet`, `blind` |
| 5. The whole | Stage 5, G4 | the passages with the section, and alone; the movement's alone at its end | `audit`, `thread` |
| 6. The lock | Stage 6 | the cited papers become canon | the finding aid |

1. **Scale.** An epigraph or a compression bridge up to about 350 words takes the short form: its question and its papers on the sheet, no separate reading pass. An essay, a forensic passage or a frame passage takes every layer in full. A section has one record sheet at G2, whatever the number of its passages, never a document per passage.
2. **The archive's slot.** The section's `chronicler.toml` names the one passage where the Thalassia Archive may show physically (`archive_slot`); elsewhere "in this archive" is not used as a citation tag (`style/chronicler_craft.md`, section 5).
3. **Research and invention are kept apart.** On the sheet a `real` or `analogue` paper is checked against its source by Claude; an `in-world` paper is the author's to decide.
4. **The finding aid** (`archive/finding_aid.toml`) holds every paper once for the book, with its standing (`real`, `analogue`, `in-world`), any printed wording, and the silences no paper settles. `chronicler.py catalog` checks it and maps every scene's `cites` to it.
5. **The referee** checks the record (the seven questions at the foot of the sheet), the reading (Stage 3) and the passage (Stage 5, item 4). Prose is judged by the author's blind ear (`claude/prose-quality-pivot-findings.md`), not by counts.
6. **After the draft,** the scene's `cites` is updated, and every new paper or new wording goes into the finding aid.
7. **Years outside a scene's span** are welcome for a paper's provenance, later testimony, or a deliberate echo or freeze; they are cut only where they leak into an upcoming scene's tension, steal a reserved canon beat, or deliver a hindsight verdict (author, 18 December 2026).
8. **Two drafts, with the pairs in view** (author, 25 December 2026). The record draft is complete, checked and not shown. The telling starts afresh from the card's `hangs_on` and `must_survive`, with two approved before-and-after pairs in the packet (`style/chronicler_craft.md`, section 3; `style/chronicler_pairs.md`). An epigraph needs only the telling.
9. **Two blind readers before G3.** `chronicler.py blind` writes their packets and prompt; each runs in a fresh context. A passage that does not hold up is told again once, then goes to the author with what the readers said. They advise; he decides.
10. **Side by side at Stage 5.** One fresh reader gets the section's Chronicler passages in a row, with the last ones of the section before, and looks only for habits: the same opening, the same device, the same kind of ending. One passage at a time hides them.
11. **When the author approves a rewrite of a passage,** the version it replaces goes into `style/chronicler_pairs.md` with his words.
