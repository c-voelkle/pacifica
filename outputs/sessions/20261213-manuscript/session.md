---
session: 20261213-manuscript
started: 2026-12-13
updated: 2026-12-13
mode: draft
status: paused-for-author
baseline:
  commit: 2eb3e79
independence: same-agent (design, build and checks); no fresh-context review of the records yet
---

# Where the chapters live in the repository, and in what form

## Brief

- **Desired outcome:** finished and drafted chapter text in the repo, outside the crowded `book-agent/revision/`, in a form reviewers and tools can read; chapter 1.1.1 moved in.
- **Authorization:** the author's messages of 13 December 2026 in the claude.ai Project: the design on the Whiteboard "Pacifica repo and manuscript structure" ("quite a good design"); both improvements (the scene record, the archive register) and the visible-break rule; the answers to the six open questions (16:00); write access and the chapter's final version (16:26). Moving `book-agent/revision/` to `canon/` and the v1 pipeline to `archive/` are later steps, not done here.

## Author decisions

| ID | Statement | Source |
| --- | --- | --- |
| D1 | The ~50-page unit (1.1.1) is a **section**, not a sequence: sequence suggests a shorter, more cohesive unit of action. | 13 Dec 2026, 15:56 |
| D2 | Sections are for planning only; readers see Book, Part and Chapter. | 15:56 |
| D3 | `tlatelolco` (1842–44) is not split without a compelling reason. | 15:56 |
| D4 | Folders and files are stable slugs; numbers come from order. | 03:52, 15:56 |
| D5 | Every scene names what it reveals, so scenes that are not needed can be pruned. | 15:56 |
| D6 | A short synopsis at every level, as well as the one-line turn, in line with the Sierpiński structure. | 15:56 |
| D7 | A visible-break rule with a defined syntax for drafters: every POV, layer or time jump formatted the same way throughout. | 14:55 |
| D8 | The scene record as the outline, and an archive register for the Chronicler's sources. | 14:55 |
| D9 | Six house-style rules for records: one-shift turns (Chronicler turns say what the passage changes for the reader); one-clause reveals, `character` only for new load-bearing traits, no duplicate reveals in a section, categories mapped; `present` apart from `mentioned`; the archive in `where` only when the reading room is on the page; `kind: bridge`; IDs for people in two or more sections or named in a CR, plants in `note`. | 17:38 (feedback written with Neon, read and agreed by the author) |
| D10 | A reveal category for law and institutions; the author's refinements to 1.1.1's records, taken where they fit the prose and the rules (see notes.md). | 17:58 |
| D11 | Long-arc threads as optional record fields `plants` and `pays-off`, checked for orphans and reading order, with a ledger and a blast-radius column on the prune sheet. | 18:23 |
| D13 | Merge PR #108 and build the book skeleton. | 19:05 |
| D14 | The author's synopses for the books and movements; 1.3.2 The Redemption Loan (CR-029); 1.3.5 Manila and Jolo with brief Elias scenes; Rizal's interchapters of August 1882 (I-10) and December 1907 (I-18), cap 3; Victoria's POV in 3.1.6; the coda "The Reading Room" after I-41; the rail travel-paper control carried in 1.3.1. 66 sections, 41 interchapters and the coda. | 21:37 |
| D15 | I-20 (Just) at Charleston and Maryville, summer 1911: the rump as Pacifica's dystopian mirror, with the Union's Parchman oath; I-34 (Kīnaʻu) at the Realm's London legation on 20–21 September 1931, with Kaʻiulani at Thalassia in 3.3.2 (the talks open in November, CR-084). Merge PR #109. | 21:53–22:02 |
| D16 | A more systematic method from 1.1.2 on, as the trilogy's template: six stages, four gates (brief, scene records, chapter 1, whole section), the author's five amendments (pantry rule, unsaid line, cross-section tic check, a lean brief beside `research.md`, the canon-amendment threshold) and his answers to Q1–Q6: 1.1.2 runs to 9 April 1847 at 14–16k words and the Chronicler compresses rather than the seam moving; the CR-112 Monterey passage is research material only; fresh-context sub-agent reviewers are non-negotiable. Written as `manuscript/PROCEDURE.md`. | 13 Dec 2026, evening |
| D17 | 1.1.2 passes G1 (23:22). The section is about a twenty-year-old earning, stretching and paying for the trust of older, prouder men, not condensed civics. Added to the brief: the relationship spine and Elias's three-beat arc; the triage of what is dramatized (at most eight set pieces; no customs arithmetic, L250 taxonomy, Santa Barbara machinery or post-Olompali wrap on the page); three or four Caleb scenes; Ynitia's question understated; the ending on the Mariposa beat, then Delorme. Q1, Q2, Q4, Q5 and Q7 agreed (Q7 locked to L227; Gantt and McKinley one-scene walk-ons; Caleb 24 in 1841); Q3 changed (open in scene at the fort); Q6 changed (no *Lexington*; saved for June 1856). Canon items go into `CR-108-R4`. | 13 Dec 2026, 23:22 |
| D18 | 1.1.2 passes G2 (14 Dec, 08:46). Q1: seven set pieces, Carson's camp a 500-word scene. Q2–Q4 approved. Q5: Hipólito Salazar neither registered nor named ("beside five other men"). Q6: Chronicler sources in Stage 3, real texts apart from the Republic's papers. Zero-sum rebalance to 23 scenes and 15,350 words: `carquinez` and `the-ridge` cut, the fort one morning, Santa Clara after the signing, the gulch entered late, the mercy at Alvarado's table only, Stockton's acceptance in `different-doors`. | 14 Dec 2026, 08:46 |
| D12 | Of the further tooling ideas: build now the affected-chapters lookup and whereabouts pins; CR-107's voice rules with the skeleton; the sources index waits for the archive register; no phrase scan for voids; `learns`, relics and travel times later or not at all. Whereabouts pins are a research step between outlining and drafting each scene, never seeded ahead. | 18:47, 18:55 |

## Work done

- Branch `tooling/manuscript`: `manuscript/` (structure, voices, section `flooded-river` with six chapter files and 22 records, notes); `tools/outline.py` (check, outline, report, prune, timeline, characters, render) with tests; `voice_check.py` reads § lines and the voice files; `lint_canon.py` lints the chapters; `preflight.py --integration` runs the manuscript check; CI workflow `pacifica-manuscript.yml`; a pointer in `AGENTS.md`.
- The chapter is r18 (the Project document, relocked 16:16), rebuilt from the uploaded r17 with the r18 log's six changes and checked against the Project text. The prose round-trips: the reader edition matches r18 paragraph for paragraph (117 of 117), and `voice_check.py` gives the same figures as on r18.
- The 22 records (where, present, turn, synopsis, reveals, cites) were written at the move; they are not author-approved.

- Evening: branch `manuscript/record-style` carries D9: `tools/outline.py` (`mentioned`, `kind: bridge`, style warnings, the frame list and ID groups in the report, bridges apart on the prune sheet), `manuscript/AGENTS.md` (the house style), and the 22 records rewritten to it, with the author's two notes from the review doc moved to `note`. Prose unchanged (the reader edition is byte-identical).

- Evening, PR #108 (`manuscript/record-style`): D10 (`institutions`, the refinements), D11 (16 threads on 13 scenes, `outline.py threads`, the prune sheet's threads column) and D12 (`manuscript/whereabouts.toml` with three pins from CR-108-R2 and CR-112; `outline.py affected CR-…`; the check fails unknown CR IDs in `canon`). The review doc carries the refreshed records, prune sheet and thread list. 25 tests; preflight 9 of 9; reader edition byte-identical.

- Night, PR #108 merged on the author's word (19:05). Branch `manuscript/skeleton`: `structure.toml` holds all 65 sections and 39 interchapters, built by script from macro outline Rev 4 (Movement 1, I-1–I-9) and Rev 3 (the rest), with titles, spans, POVs and plan text taken from the tables and checked against them; book and movement titles, spans, spines and drafted synopses. `tools/outline.py`: planned sections, interchapters (numbered I-n, no chapter number), `manuscript/cast.toml` with CR-107's rules (twelve Core POVs, the Five with young Logan's 1862–65 exception, one non-Core POV per interchapter, R5 caps, death and `until`), the spine-on-the-page report. 30 tests; preflight 9 of 9; reader edition unchanged but for the movement title.

- Late, branch `manuscript/procedure`: `manuscript/PROCEDURE.md`; the record fields `build`, `unsaid`, `weight` and the chapter `mode`; `tools/prose_audit.py` (openers, tics) with `manuscript/style/tics.toml`, standing in for `lint_book_tics.py`/`lint_prose.py`, which are not in the repo; working files (`brief.md`, `research.md`, `notes.md`) excluded from the chapter scans; `manuscript/1-founding/1.1-road-west/1.1.2-monterey-split-keys/brief.md`, Stage 1 of 1.1.2, for G1.

## Open

- Q1: the records' wording: the author's review gave the house style (D9); the rewritten records await his read.
- Q2: `third-winter` is the one `reveals: none` scene (three sentences), so it heads the prune sheet.
- Q3: synopses for the books and movement 1.1; the movements' titles.
- Q4: the archive register (canon, so a CR): the Chronicler's `cites` are free text until it exists.
- Q5: CR-107's wording (section, the break rule) and the style skill still to be amended; `beats.json` to retire once stubs exist.
- Q6: people on the page without registry IDs: Ynitia, Cantúa, de la Torre and others (`tools/outline.py report`).

- Q7: the author's read of the 16 thread slugs (review doc, "Threads").
- Q8–Q10 settled by D14 (synopses, the coda, the spine: Book III's longest run is now 3, Book II's 4).
- Q11: settled by D14 and D15. Before drafting I-20: is Mary Matthews Just alive in 1911, and where is Just that summer.
- For the housekeeping CR, CR-107's wording: 66 sections, 41 interchapters and the coda; R5 adds Rizal (three); R3/R6 and the POV tables for 1.3.5 (Elias) and 3.1.6 (Victoria); section and break-rule terms (Q5).

## Resume here

- **1.1.2: all six chapters drafted and through the author's rounds (14 December 2026).** Chapter 7 r3, 8 r4, 9 r4, 10 r3, 11 r3 (ending the author's), 12 r5; about 16,600 words against the 17,000 ceiling. Every round, thread reply and Claude Doc link is in `notes.md`. `CR-108-R4` is at revision 6, preflight clean, every decision APPROVED (R-15 to R-32); A11 (the Mariposa deed, 14 February 1847) and A12 (L232 without "at Santa Barbara") added; 1.1.1's Taos page now says "hanged outside the Taos jail". Next: the author's pointers on chapters 10 and 11 (15 December); the whole-section Pass A and Pass B; the G4 doc (reader edition, records in a second tab); the lock; integration of R4 (L232, L237, L248, L281, L286; registry; `cr_facts.py apply`; `historical_background.md` with Cleland, Appendix, page to confirm; AGENTS.md 489 → 499). An open question to the author: the clause on the authority under which Caleb brings the seven to the gate.
- PR #110 (procedure, brief) and the author's PR #111 (`lint_prose.py`, `lint_book_tics.py`, `stage2_harness.py`) are open with no overlapping files. Whichever merges second points `PROCEDURE.md` Stage 5 at the author's tools in place of `prose_audit.py`'s tic report.

- **PR #108 merged (19:05); PR #109, the skeleton, merged on the author's word (22:02).**
- Next: 1.1.2's stubs (chapters and scene records from its plan and CR-108–CR-112), then its historical people's pins researched before drafting; `beats.json` retires once Book I is stubbed.

- **PR #107 merged to `main` on the author's word (16:46).** The Project document `claude/ch-1-1-1-redraft.md` is marked as moved; the chapter's text lives only in `manuscript/1-founding/1.1-road-west/1.1.1-flooded-river/`.
- Next: the author's corrections to the records, then the archive register CR and the CR-107 terminology amendment.

### 15 Dec — layout in reading order
Author asked for numbered, nested folders (chose: nested by book and movement; chapter files by reader number). `outline.py layout [--apply]` added; 120 git moves; tools, CI, AGENTS.md, PROCEDURE.md and path references updated. Checks: outline 0/0, lint_canon clean, 40 tests, voice 0 OUT, preflight 9/9. Next: Andi's pointers on ch10–11, then the whole-section Pass A/B and G4.

### 15 Dec — G4, the lock and CR-108-R4 integrated
Stage 5: Pass A (11 MUST, 41 SHOULD) and Pass B over the whole section; 57 fixes laid as suggestions in the G4 doc (https://claude.ai/artifact/7e4GvNm2kNvb9eZoDGZkNH) with a decision sheet (D1–D6) and the records tab. The author decided every suggestion and approved D1–D6 (14:34), then authorized the lock and integration (14:42). Section 1.1.2 locked at 16,760 words (07 r4, 08 r5, 09 r5, 10 r6, 11 r5, 12 r6). CR-108-R4 revision 8 integrated: storyline, register entry and facts, ten registry IDs (499), historical background, AGENTS.md. Preflight --integration 9/9. Next: section 1.1.3 (brief: Marshall enters there); PR #110 waits for the author's merge.
