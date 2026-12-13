---
session: 20261213-ch111-review
started: 2026-12-13
updated: 2026-12-13
mode: integration
status: paused-for-author
baseline:
  commit: 19e4f2a
independence: one fresh-context review of chapter 1.1.1 r13 in the claude.ai Project (a separate agent given the chapter, the amendment sheet and repo canon only); the integration itself is checked by preflight, not reviewed again.
---

# Chapter 1.1.1 after review: CR-108-R2

## Brief

- **Desired outcome:** the canon decided while reviewing chapter 1.1.1 (r5 → r15) carried into the repo, so canon follows the chapter instead of drifting from it.
- **Authorization:** the author's messages of 13 December 2026 (11:40 to 13:59), quoted in `CR-108-R2.md`; push authorized at 13:59.

## Author decisions

- History corrections (11:40, 11:42), the corn (12:00), Carson's fire in 1835–36 and the Chronicler's lacuna (11:55, 12:00, 12:02).
- Canon follows the chapter (12:20); the Olompali kill kept and deferred, Pruett a saddler, Veracruz, Henry named once (12:27).
- The fresh-context review's fixes, the Council House as McLeod gives it, Lanuza of Mexico City (13:31).
- `D-25` replaced by an archive fact (13:49); Hannah signed the mortgage (13:53).
- The book-wide rule of visible breaks at every POV, layer or time switch is deferred to a session on repo and workflow organization (13:59).

## Work done

- `integration/cr-108-rev21` (PR #106, on top of `CR-108-R1`): `CR-108-R2.md`; storyline L176, L191, L195, L206, L217, L220, L222, L264 and unresolved item 1; five character entries; historical anchors (Dacier and family-Bible VERIFYs closed); register, `CR-108.md` pointer, `AGENTS.md`; `book-agent/revision/voice_check.py` (rebuilt checker). `preflight.py --integration` 7/7.
- The chapter itself (r15) stays in the Project as `claude/ch-1-1-1-redraft.md`; it is not in the repo.

## Resume here

- **PR #106 now carries `CR-108-R1` and `CR-108-R2`; the merge to `main` is the author's.**
- Chapter 1.1.1 r15 needs the author's relock (header still says "LOCKED 12 Dec").
- Matthew Wright Martin's mother's $2,000 reward was cut from the chapter in r14 on the review's word that no source mentions it; `historical_background.md` (CR-108-R1) cites the *Annals of Iowa* for it. Ask the author whether to restore the line.
- Later: the visible-break rule into `CR-107` and the style skill; where chapters live in the repo.
