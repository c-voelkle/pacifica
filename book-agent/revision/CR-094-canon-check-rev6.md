# CR-094 Revision 6 — Fresh-Context Canon Review

**Date:** 1 December 2026
**Reviewer:** Fresh-context research subagent (`165a4aaf-137b-4bd1-967d-3296cc0c3d10`)
**Target:** `book-agent/revision/CR-094.md` Revision 6 (`f671992`) against live `main` (`7088f0f`)
**Verdict:** **Needs small fixes** (all five Must-fix items, seven Should-fix items, and two Nits applied in Revision 7).

---

## Must-fix

1. **Wrong section number for `L856` (`A7 #4` and `## B`):** `L856` sits in **§19** (`L852`), not §17. **Fixed in Rev 7.**
2. **Emperor Hàm Nghi's age in August 1932 (`A2` and `A7 #10`):** Born 3 August 1871, he turns **sixty-one** on 3 August 1932 (`1932 − 1871 = 61`). **Fixed in Rev 7.**
3. **Mid-paragraph insertion at `L856` (`A7 #4`) breaks `CR-079`'s pronoun `"he"`:** Inserting a sentence about Varigny directly before `<!-- CR-079: Muybridge and Le Prince --> In 1878 he asks her...` makes `"he"` refer to Varigny instead of Kalākaua. **Fixed in Rev 7** by making `A7 #4` a short new paragraph right after `L856`.
4. **Mid-paragraph label-scope overwrites at `L229` (`A7 #1`) and `L1267` (`A7 #6`):** Inserting `**[PROPOSED — CR-094]**` mid-paragraph silently re-attributes trailing `CR-028` sentences at `L229` and the trailing `CR-088` sentence at `L1267`. **Fixed in Rev 7** by making `A7 #1` a short new paragraph after `L229` and appending `A7 #6` at the end of `L1267` (after `frame the new city.`).
5. **`C-1886-HUE-WITHDRAWAL` party/obligation mismatch (`## E`):** Kept the commitment body strictly to `FR`/`CN`/`VN` terms and moved Manila's separate 1886 papal evacuation and amnesty credit condition into a context note. **Fixed in Rev 7.**

## Should-fix

1. **Label discipline in `A7` vs `## Decisions`:** Aligned Rev 2/4/5 spans in `A7 #3` and `A7 #11` to `PROPOSED` until `D-9`/`D-11`–`D-13` are approved on sign-off. **Fixed in Rev 7.**
2. **Duplication between `A7 #3` (`L806`) and `A7 #4` (`L856`):** Trimmed `A7 #4` so it carries Varigny's biography, Victoria correspondence, and Panama warnings without repeating the 1885 Beijing relay verbatim. **Fixed in Rev 7.**
3. **Bridge `A7 #3` to `L879` (`CR-074`):** Clarified that the Pacific Company guard detachment *"lands via Chinese-held Tamsui to guard the miners at the inland Keelung coal pits"*. **Fixed in Rev 7.**
4. **Section label on `A7 #8` and `## B`:** Changed `§29 / §30` to `§30`. **Fixed in Rev 7.**
5. **`A4` `MODEL` table war-debt progression:** Changed 1920 unfunded principal to `~$0.55 B`, growing with unpaid interest to `~$0.60 B` upon 1926 funding (parallel to Mellon–Bérenger), then amortizing to `~$0.58 B` in 1932. **Fixed in Rev 7.**
6. **`C #2` Ralston recusal precision (`L1147`):** Changed `"on Ralston's bond syndicate"` to `"on the Treasury canal syndicate Ralston arranged"`. **Fixed in Rev 7.**
7. **Prose density & polish in `A7`:** Split `A7 #10` into two paragraphs (Đại Nam/Cochinchina/1932, then New Caledonia/French Oceania); trimmed `"displaces France at every hinge of the world"` (`A7 #5`) to `"buys up whatever France breaks"`; cut `"embodies the reversal:"` (`A7 #6`); separated the four cards in `A7 #11` with semicolons. **Fixed in Rev 7.**

## Nits & Verified Clean

- **Nits applied:** Tightened `A7 #12` to `"which power runs Europe's one small heavy-water pile"` and matched `ledger.toml`'s `status = "PROPOSED"` convention in `## E`.
- **Verified clean:** Every cited `L### ("...")` anchor matches `master_storyline.md` verbatim; registry count (`434 → 449`), all 10 existing IDs, 15 new IDs, 19-item `Fact changes` JSON and 4 forbidden regexes check out cleanly; `VN` does not collide in `ledger.toml`; `~$0.58B` Treasury war debt fits inside `finance/CR-083-086-workbook.md`'s `$809.3m` non-UK ceiling; all Rev 6 historical dates and ages check out cleanly.
