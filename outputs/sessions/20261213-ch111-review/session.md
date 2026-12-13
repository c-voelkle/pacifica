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

## Afternoon: the Llano (CR-108-R3)

- The author raised the expedition's geography (15:25): Elias, who knew Taos, would know the Red does not run to the mountains. Sources showed the officers' route (Falconer) was sound and the Wichita mistake, the guides' desertion, 20 August at the Red and Camp Resolution came in that order.
- Decided: option B, the scene at Camp Resolution (15:33); Elias goes to return the Colonel's book; r16 with the Martin reward restored (15:37); "Nobody asked the interpreter" cut as told, not shown, and the history notes pushed as a new revision (15:45). Chapter now r17 in the Project; amendment sheet item 18, `D-59`; here `CR-108-R3`, `R-14`.

## Resume here

- **PR #106 (`CR-108-R1` to `CR-108-R3`) merged to `main` on the author's word (16:16).**
- Chapter 1.1.1 relocked at r18 (author, 16:16) after four small fixes; PR #106 merged on the author's word.
- Later: the visible-break rule into `CR-107` and the style skill; where chapters live in the repo.
