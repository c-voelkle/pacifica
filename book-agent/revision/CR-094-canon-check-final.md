# CR-094 Revision 14 — Final Fresh-Context Review

**Date:** 2 December 2026
**Reviewer:** Fresh-context research subagent (`e06ab87f-1314-4f0d-b633-be14dab0a2fa`)
**Target:** `book-agent/revision/CR-094.md` Revision 14 (`32aa545`) against live `main` (`7088f0f`)
**Verdict:** **Ready with minor fixes** (all 3 Must-fixes and 6 Should-fixes applied in Revision 15).

---

## Must-fix (all applied in Rev 15)

1. **Capital in 1885–1899 (`A1`, `A6.1`, `A6.3`, `C #1`, `D-14`):** Live canon (`L254`, `L372`, `L840`, `L932`, `L949`) keeps California's member-state government at Sacramento (1849–1887; Silas's inland command headquarters from 1887), while the Confederation's capital sits at **Monterey** (1856–1885) until the 1885 Seat of Government Act moves it to **Thalassia**. Fixed to **Monterey** for spring 1885 (one of Monterey's last acts as confederal seat) and **Monterey/Thalassia** (and **Thalassia and Honolulu**) for 1885–1899.
2. **Kaʻiulani's Qing-court start date (`A6.5`):** Changed `from 1897` to **`from 1902`** (`L858`, `L1280`; in 1897 she begins court Chinese in Honolulu).
3. **`C-1926-FR-DEBT-FUNDING` ledger schema (`## E`):** Replaced `open-ended` with **`until = 1988`, `term_years = 62`**, matching `ledger.toml` and `C-1923-UK-FUNDING`.

## Should-fix (all applied in Rev 15)

1. **Pronoun clarity in `A7 #7` (`L1312`):** Changed `"In Paris he deals plainly"` to **`"In Paris Julian deals plainly"`** after *"Ballin becomes a friend."*
2. **Reading-order fix for the 1896 Hongay audience (`A7 #13` vs. `A7 #10`):** Moved the autumn 1896 Cần Chánh Hongay concession audience into **§25** immediately after `L1100` (right before `L1102`/`L1104`'s 1898–99 war), keeping §33 (`A7 #10`, after `L1786`) focused cleanly on the 1896–1932 Đại Nam, Mekong, Nguyễn Tất Thành, and New Caledonia arc.
3. **`A7 #3` (`L806`) paragraph length:** Split the ~410-word single block into three crisp paragraphs (Keelung/Pescadores/Courbet; Huế/24 Dec Chamber vote/Madagascar Tamatave→1895→1927; 1886 withdrawal/Chinese seal/rival Catholic protectors).
4. **`A7 #4` (`L856`) wording:** Changed `"open Chamber figures"` to **`"candid Chamber figures"`**.
5. **Commissioner Perrin date (`A1` & `A7 #1`):** Aligned with `Sources` (arrives aboard the *Sérieuse* in December 1850, presents ten renewed demands in February 1851).
6. **Metadata / horizon formatting nits:** Fixed `## Unresolved items` → **`# Explicitly unresolved canonical decisions`** (`L2080`) in `A7 #12`; cross-referenced `C-1896-HONGAY-CONCESSION` in `D-7`/`D-8`; and formatted post-1932 lifespans in `A2`/`A6` consistently as `(b. YYYY; *hist.* d. YYYY)`.

## Verified Clean

- All 15 `A7` anchors, section numbers, and label scopes verified verbatim against live `master_storyline.md`.
- All 11 existing IDs, 15 new IDs (`434 → 449`), 19 `Fact changes` JSON entries, 4 forbidden regexes, new ledger party `VN`, protected intents, off-page Belbin discipline, `CR-086` food-lever & Herriot rules, finance ceiling (`$809.3m`), and historical dates/ages verified clean.
