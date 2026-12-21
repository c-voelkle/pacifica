# The manuscript: instructions for drafters

Every section is built by the six stages and four gates of [`PROCEDURE.md`](PROCEDURE.md); this file holds the rules they refer to.

This folder holds the novel's text. Canon (what is true in Pacifica) lives in `book-agent/revision/`; the models live in `finance/`, `population/`, `energy/` and `commitments/`. The manuscript reads canon and never the reverse: anything a draft invents that later chapters must honor goes back into canon through a CR or an amendment, and is never read out of the prose as canon.

## Layout

```
manuscript/
  structure.toml            books → movements → sections, in reading order
  cast.toml                 CR-107's cast rules: the twelve Core POVs, the Five, interchapter caps
  whereabouts.toml          pins: where a person has to be, or cannot be, and on whose authority
  PROCEDURE.md              how a section is built: six stages, four gates
  style/voices/<voice>.toml one file per voice: its layer, profile and measured targets
  style/chronicler_craft.md how the Chronicler works: the card, the packet, his moves, the referee
  archive/finding_aid.toml  every paper the Chronicler reads, once for the book, and the silences
  style/tics.toml           watch words for the cross-section tic report
  style/walkons.toml        build words, person nouns and caps for tools/lint_walkons.py and the walk-on register
  1-founding/                            a book: <n>-<book>
    1.1-road-west/                       a movement: <n.n>-<folder in structure.toml>
      1.1.2-monterey-split-keys/         a section: <number>-<slug>
        section.toml                     title, span, when, voices, synopsis, turn, chapter order (and plan, while planned)
        brief.md                         Stage 1: canon, cast, voices, conventions, open questions
        research.md                      Stage 3: sourced particulars and whereabouts, a pantry for the drafter
        chronicler.toml                  the cards of the section's Chronicler scenes (tools/chronicler.py)
        notes.md                         decisions, waivers, review rounds, the lock log
        07-monterey.md                   one file per chapter, numbered as the reader numbers it
      1.1.2a-I1-jessie-washington-1847/  an interchapter, after the section it follows
  3-concord/3.3-the-slump/coda-2026/     the coda keeps its slug
```

- **Book → Movement → Section → Chapter → Scene.** Three books and nine movements (CR-107). A section is the planning unit of about fifty paperback pages that CR-107 and the macro outline call a "chapter" (1.1.1 is a section). Sections are not printed: readers see Book, Part (the movement) and Chapter.
- A **chapter** is about ten pages and one file. It is the unit that is drafted, reviewed and locked.
- A **scene** is one voice in one stretch of time. It opens with a § line. A chapter holds several.
- An **interchapter** (CR-107 R3) is a unit of its own between sections: 800–1,500 words, headed by place and date, one non-Core POV. Its folder's `section.toml` says `kind = "interchapter"` and gives `heading` (place and date) and `person`. Interchapters are numbered I-1 to I-41 in reading order and take no section or chapter number; the reader sees the heading.
  - **Tenses in a first-person interchapter told from inside one day** (author, 21 December 2026; CR-108-R10 D-2): the day itself in the simple past; anything earlier enters in the pluperfect and may slide into the simple past once anchored, returning to the day on one of its own actions; what is earlier inside a flashback takes the pluperfect again; what lies ahead takes "would" or "was due". No "this morning" framing and no present-tense asides. Scripture, dialogue and a stated "now" keep their own tenses. An interchapter told over a longer stretch, or as a document, sets its tenses in its brief.
- The **coda** (`kind = "coda"`, "The Reading Room") is the Chronicler's closing at c. 2026, a unit of its own after I-41 (author, 13 December 2026, 21:37). It is his alone and takes no number.
- **Folders follow reading order** (author, 15 December 2026). The slug is a unit's identity in `structure.toml` and `section.toml`; numbers (1.1.1, I-1, Chapter 7) come from the order there, and the folders and chapter files carry them so a listing reads in book order. When units move or chapters are added, `python3 tools/outline.py layout` shows the renames and `--apply` makes them with `git mv`; `outline.py check` warns while a name is out of date. `--section` in every command takes the slug or the number (`--section 1.1.2`).

## A chapter file

```
+++
dateline = "Main Plaza, San Antonio de Béxar, Republic of Texas · 19 March 1840"
synopsis = """Two to four sentences."""
turn = """What is different at the end of the chapter."""
canon = ["CR-108", "CR-108-R2"]     # the CRs the chapter relies on
mode = "mixed"                      # pov, chronicler or mixed (PROCEDURE.md, Stage 2)
mode_note = "Why this mode."
draft = "r18"                       # the author's draft label
locked = 2026-12-13                 # only when the author has locked it
+++

> An epigraph, if any: a quote before the first scene.

§ council-house · elias · 1840-03-19
<!--
where: Main Plaza, San Antonio de Béxar
present: CT-ELIAS, Matilda Lockhart, the lieutenant
turn: What is different when the scene ends, in one line.
synopsis: Two to four sentences.
reveals: character: what the scene shows the reader that no other scene has.
status: locked
-->

The prose of the scene.

§ whose-voice · chronicler · 1840-03/1882
<!--
…
cites: the commissioners' report of 20 March 1840; …
-->

The next scene's prose.
```

### The § line

`§ <slug> · <voice> · <when>`, alone on a line, followed at once by the record.

- **slug**: lowercase words joined by hyphens, unique within the section.
- **voice**: a file in `style/voices/` (`elias`, `caleb`, `chronicler`, …). The voice decides the layer and the rules: the measured targets that `voice_check.py` applies, and for the Chronicler the sourcing rule.
- **when**: story time, `YYYY`, `YYYY-MM` or `YYYY-MM-DD`, or a range `start/end` (`?` for an open end). For the Chronicler it is the period the passage covers; his own present is always c. 2026.

### The visible-break rule

Every change of voice is a new scene, and so is every cut in time or place that the prose does not carry the reader across. A skip the narration bridges ("In January a string came up from Tepic") stays inside its scene. **Never type `* * *`**: the build draws the break at every § line except a chapter's first. Do not use the older `<!-- layer: -->`, `<!-- pov: -->` or `<!-- year: -->` markers, and no headings inside a chapter (titles and datelines are front matter).

### The record

| Field | Needed | What it holds |
|---|---|---|
| `where` | always | the places, plainly |
| `present` | always | everyone physically on the page, unnamed people who speak or turn the scene included ("the deputy"): registry IDs where they exist, names otherwise. A walk-on (no ID) carries its distinguishing particular, physical or not, in parentheses at the end of its entry, `the paymaster (counts each stack twice, the second time with his lips)`: the walk-on register, which `outline.py walkons` lists and `outline.py check` keeps distinct (PROCEDURE.md, the walk-on rule). Commas inside the parentheses are allowed. In a Chronicler scene: `CT-CHRONICLER`. |
| `mentioned` | optional | people the passage cites or names who are not on the page: the dead, the sources, everyone the Chronicler writes about |
| `turn` | always | one line: what is different when the scene ends. The outline's shortest form. |
| `synopsis` | always | two to four sentences. The same field sits on chapters, sections, movements and books, so the outline zooms the way the structure does. |
| `reveals` | always | `category: line` — what the scene shows the reader that is new: food, culture, technology, architecture, science, economy, institutions, alternate history or character. `none: reason` marks a scene for the prune sheet. |
| `cites` | Chronicler | the sources the passage renders; the Chronicler renders only what a source gives him, or says that it does not (CR-108-R1) |
| `status` | always | `stub` → `drafted` → `reviewed` → `locked` |
| `flashback` | optional | `yes` lets a POV scene go back in time |
| `kind` | optional | `main` (the default), `vignette` or `bridge` (a short transition; the prune sheet lists bridges apart) |
| `note` | optional | what a thread is and where it is meant to pay off, first appearances, anything that is not the turn or the reveal |
| `plants` | optional | slugs of long-arc threads this scene starts (`flag-rule, big-bar-gold`); each thread is planted once |
| `pays-off` | optional | slugs of threads this scene pays off, inverts or settles; the plant must come earlier in reading order |
| `target` | optional | a word target for a stub; soft, ±20% (PROCEDURE.md, Stage 4) |
| `build` | stubs | where the scene enters (a first moment, never a state relative to the POV character's arrival), its two or three concrete particulars, and where it stops (PROCEDURE.md, Stage 2) |
| `unsaid` | stubs | the one thing the scene must never state aloud; the reviewer checks for leaks |
| `weight` | stubs | `set-piece`, `scene` or `bridge`: how deep the research goes |

### House style for records (author, 13 December 2026)

1. **`turn` is one irreversible shift**, about 15–22 words (the check warns above 25), and it does not repeat the synopsis. A Chronicler scene's turn says what the passage changes for the reader: the illusion it punctures, the later file it links to, or the silence it exposes. Never merely "the sources disagree" or "the papers cannot tell".
2. **`reveals` is one clause.** Milestones ("first appearance of the archive") go in `note`, plants in `plants` (rule 7). `character` is kept for a new, load-bearing trait, habit or rule not shown before, never a restatement of the plot. No two scenes in a section lean on the same reveal. Nine categories (the author's eight and `institutions`, added 13 December 2026, 17:58): law, treaties, courts, writs, offices and official papers → institutions; credit, tax, prices and trade → economy; press, schools, customs and manners → culture; what the divergence changes in the world's events → alternate history.
3. **`present` and `mentioned` are kept apart** (see the table). The checks run ages and deaths on `present` only.
4. **`where` names the Thalassia Archive only when the reading room of c. 2026 is on the page** (CR-107 R7); otherwise it lists the historical places the passage covers. The report lists those scenes as the places where the frame shows through.
5. **`kind: bridge`** marks a genuine short transition, so the prune sheet keeps it apart from scenes to cut. A bridge may reveal `none`; any other scene that reveals nothing is flagged.
6. **Registry IDs:** a person who recurs across two or more sections, or who is named in a CR, gets a `CT-` ID (through the registry's own process); a one-section extra stays a plain name. The report lists names without IDs in those two groups.
7. **Threads** (author, 13 December 2026, 18:23): a scene that starts something a later scene must answer names it in `plants` with a short slug, and the answering scene names the same slug in `pays-off`. A thread is planted once; a scene that only mentions it again records nothing; a thread may be paid off more than once (the flag rule in 1862–63 and inverted at the Altai siding in 1921). Tag only what a reader would miss if it were cut: threads that cross sections, or that the `note` already records. The check fails a payoff with no plant, a payoff that comes before its plant in reading order, a thread planted twice, and a slug that is not lowercase words joined by hyphens. A planted thread with no payoff yet is not an error: `outline.py threads` lists it as open, and a stub may carry the payoff ahead of drafting. The prune sheet's threads column shows what each cut would break.

A **stub** is a § line and its record with no prose under it. Stubs are the outline: write them ahead of drafting, and drafting fills them in. A chapter's status is its lowest scene's.

## The skeleton

`structure.toml` lists all 66 sections, 41 interchapters and the coda in reading order (from the macro outline: Rev 4 for Movement 1, Rev 3 for the rest, author, 13 December 2026, 19:05; amended by the author at 21:37 with 1.3.2 The Redemption Loan, Rizal's interchapters of 1882 and 1907, Victoria's POV in 3.1.6 and the coda). Where the author has changed a unit, its `plan_source` says so. A **planned** section or interchapter has a folder with only `section.toml` and `chapters = []`: its `title`, `span`, `when` (the § line's time format), `voices` (its POVs), and the outline's material in `plan` with `plan_source`. `plan` is planning, not canon. When a section is stubbed, its chapter files are created, `chapters` lists them, and `synopsis` and `turn` become required; `plan` may then go.

`outline.py outline --level section` reads the whole skeleton; `report` counts planned and written units, lists the sections still without a synopsis, and shows **the spine on the page**: the longest run of sections in each book with none of the book's spine (CR-107 A3, `spine` in `structure.toml`) among its POVs.

## The cast rules (CR-107)

`manuscript/cast.toml` holds CR-107's rules as data, and the check applies them to every section's `voices` and every scene's voice:

- Outside an interchapter only the **twelve Core POVs** hold POV (R2); the Chronicler is a layer, not a POV.
- **No member of the Five** holds POV in any tier at any date; young Logan Turner in 1862–1865 is the one exception (A4.1). A future seat-holder is added to `five.members`.
- An interchapter holds **one non-Core POV**; only the montage of 1 August 1932 (`montage = true`) holds more.
- **Caps** (R5): the figures in `interchapter_caps` may recur up to their number; anyone else has one interchapter.
- No POV after the person's death in `canon_facts.toml`, or after a Core POV's `until` (Sibert, October 1927).

The rules change only through a CR, and `cast.toml` with it.

## Where people are

`present`, `where` and the § line's time already say where everyone on the page is; `outline.py characters CT-…` lists a person's scenes in story order, with place and age. What the scenes cannot know is where history or canon puts a person *outside* them: Carson is in the northern mountains every winter but one while Elias is at Taos (CR-108-R2 A3). Such a constraint is pinned in `manuscript/whereabouts.toml` (format in the file's header): a person, a window in the § line's time format, `at` or `not_at` (words the scene's `where` must or must not name) and a `source`.

- **Pins are a research step between outlining and drafting** (author, 13 December 2026, 18:55). When a scene's record is ready and before its prose is drafted, every historical person in its `present` is checked for its dates, against the CRs and the sources, and every constraint found is pinned. The file is never seeded ahead of the scenes that need it.
- A pin carries its authority in `source`: the CR, or the historical source with page. A pin with no source is an error.
- The check fails a scene that lies wholly inside a pin's window and breaks it, and warns when the scene only overlaps the window (a year against a month): then check the day.
- A pin binds `present` only. The Chronicler may write about anyone anywhere.
- Changing a pin changes canon's reading of a source: the CR that fixed it is amended, or the source is corrected in `notes.md`.

## Which chapters rest on a CR

Each chapter's front matter lists the CRs it rests on in `canon`; the check fails an ID that is not in `change_requests.json`. When a CR is amended, `python3 tools/outline.py affected CR-108` lists every chapter whose `canon` names it or any of its amendments (`CR-108-R2`), with status and lock date. A named amendment (`CR-108-R2`) matches only itself. Those are the chapters to recheck; a locked one reopens only on the author's word.

## Working rules

- **Locked chapters** change only on the author's word. Record the change in the section's `notes.md` (date, what changed, the approval), bump `draft`, and keep `locked` as the relock date.
- Write records in plain words; they are read by the author in the generated outline and prune sheet.
- `present` uses registry IDs so the checks can find people; a name without an ID is listed in the report as a candidate for one.
- Before handing over a draft, run:

```
python3 tools/outline.py check                                   # structure, records, people, time order
python3 book-agent/revision/voice_check.py <section folder>   # each voice against its profile
python3 book-agent/revision/lint_canon.py                         # dates, ages and IDs against canon (chapters included)
```

- Reading aids: `tools/outline.py outline --level scene`, `report`, `prune`, `threads`, `walkons` (the walk-on register, and the walk-ons of unlocked chapters still without a particular), `affected CR-…`, `timeline`, `characters CT-…` (scenes and pins), and `render --edition reader|review` (the review edition labels every scene with its voice and time).
- Walk-on lint, a gate after each chapter: `tools/lint_walkons.py --section <slug>` (a physique word on more than two characters a section, the "He was a … man" shape or a rounded age more than once a chapter, caps in `style/walkons.toml`; locked chapters never fail on their own).
- Prose diagnostics, never gates: `tools/prose_audit.py openers --section <slug>` (each paragraph's opener beside the sentence before it) and `tools/prose_audit.py tics` (cross-section house formulas).
- A CR that changes a fact (`cr_facts.py preview`) now also lists the chapter passages that still state the old value.
