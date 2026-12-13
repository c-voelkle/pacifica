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

## Work done

- Branch `tooling/manuscript`: `manuscript/` (structure, voices, section `flooded-river` with six chapter files and 22 records, notes); `tools/outline.py` (check, outline, report, prune, timeline, characters, render) with tests; `voice_check.py` reads § lines and the voice files; `lint_canon.py` lints the chapters; `preflight.py --integration` runs the manuscript check; CI workflow `pacifica-manuscript.yml`; a pointer in `AGENTS.md`.
- The chapter is r18 (the Project document, relocked 16:16), rebuilt from the uploaded r17 with the r18 log's six changes and checked against the Project text. The prose round-trips: the reader edition matches r18 paragraph for paragraph (117 of 117), and `voice_check.py` gives the same figures as on r18.
- The 22 records (where, present, turn, synopsis, reveals, cites) were written at the move; they are not author-approved.

- Evening: branch `manuscript/record-style` carries D9: `tools/outline.py` (`mentioned`, `kind: bridge`, style warnings, the frame list and ID groups in the report, bridges apart on the prune sheet), `manuscript/AGENTS.md` (the house style), and the 22 records rewritten to it, with the author's two notes from the review doc moved to `note`. Prose unchanged (the reader edition is byte-identical).

## Open

- Q1: the records' wording: the author's review gave the house style (D9); the rewritten records await his read.
- Q2: `third-winter` is the one `reveals: none` scene (three sentences), so it heads the prune sheet.
- Q3: synopses for the books and movement 1.1; the movements' titles.
- Q4: the archive register (canon, so a CR): the Chronicler's `cites` are free text until it exists.
- Q5: CR-107's wording (section, the break rule) and the style skill still to be amended; `beats.json` to retire once stubs exist.
- Q6: people on the page without registry IDs: Ynitia, Cantúa, de la Torre and others (`tools/outline.py report`).

## Resume here

- **PR #107 merged to `main` on the author's word (16:46).** The Project document `claude/ch-1-1-1-redraft.md` is marked as moved; the chapter's text lives only in `manuscript/sections/flooded-river/`.
- Next: the author's corrections to the records, then the archive register CR and the CR-107 terminology amendment.
