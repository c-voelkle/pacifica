# Self-Review (in session) — `CR-106.md` (Revision 4)

- **Reviewed:** `book-agent/revision/CR-106.md`, Revision 4 (branch `draft/cr-106`, commit `b92789e`), against `master_storyline.md` on `main` (`d77a208`), `AGENTS.md`, `CR-058.md` and `CR-084.md`.
- **Independence:** self-review. The reviewer had read `CR-106-review.md` and `CR-106-review-2.md` and the drafting history in the CR; it was not a fresh context.
- **Mechanical checks:** `preflight.py --draft` 0 errors, 0 warnings; all 20 `## B` targets occur exactly once in `master_storyline.md`; label restores after each insertion are correct (including `CR-021` for the western-squadron sentence on `L1742`, which is that sentence's true origin).
- **Author disposition:** all twelve findings applied as Revision 5 (`D-15`; the author, 7 December 2026, 14:25: *"please apply all the fixes for rev 5"*).

## Should fix

- **R1. The Fanning clause on `L1489` rests on a misreading of `CR-084` `T-B5c`.** The draft cited `T-B5c` as a ruling that the room does not read the dominions' traffic at Fanning. `T-B5c` was left `OPEN` by the author on 24 November 2026 ("Fanning cipher-room reading stays `OPEN`/unstated"). Canon has `L1959` instead: from the autumn of 1932 the room does not read the dominions' traffic there, because the partner rule is extended to them in 1932. Before 1932 the dominions are not partners and Fanning is British ground, so "never" had no ground. **Fix:** drop the clause; `L1959` covers 1932 onward.
- **R2. The intercepts proved what the room could not see.** `L1756` (new) and `A2`/`A4`/`D-2` had the intercepts tie London's financial squeeze on Tokyo, the Baku review and the Batum orders into one cabinet push. By the CR's own boundary the room reads only overseas circuits, so anything showing the City acting on cabinet direction would be domestic traffic; `L1726 ("London's acceptance houses are the first to pull out")` gives the withdrawal a market cause; and `A1` itself has Whitehall seizing a chance. The draft turned a market panic into a British plot without listing it as a tension. **Fix:** the intercepts show the Admiralty's Batum orders and the Foreign Office's Baku instructions moving in step while the City pulls out of Tokyo, and Julian reads them as a cabinet using Japan's panic.
- **R3. `L1489` put the 1927 reach in 1925.** `L1669 ("From that summer the cipher room reads British official traffic in China and the Pacific")` limits 1925 to China and the Pacific, and `A4` dated the extension to spring 1927. "The Straits" was ambiguous (Settlements or Turkish), and Batum is on the Black Sea, not the Caspian. **Fix:** China and the Pacific from 1925; the Turkish Straits and the Black Sea by 1927.

## Motive and character

- **R4.** Iaukea, Victoria's man, takes office under an imposition she opposes (`L1751 ("Victoria supports the Concord and opposes its illegal imposition")`), and the draft did not say whether he asked her. **Fix:** he asks; she tells him to take it so that her own man holds the ministry; the 1928 Act of Indemnity covers his acts.
- **R5.** Victoria's quarrel over the seal sat beside her 1928 Senate work without touching it, and her stated reason for silence ("unwilling to undermine the Realm before foreign powers") read as general while she opposes the imposition that year. **Fix:** her silence covers the seal only, and she keeps the quarrel out of her work for the Concord's consent.
- **R6.** "Retires on age at seventy-five" implied a rule the CR had just said does not bind the office. **Fix:** "retires at seventy-five".
- **R7.** "Hargrave … under him" merged Pacifica's own Foreign Office with the common ministry; Japan keeps its own Foreign Minister (`L1676`). **Fix:** Hargrave stays on Pacifica's Foreign Office, which briefs the common ministry without reporting to it, and leaves `L1742`.
- **R8 (optional, taken).** `L2015` has London assume "since 1927" that its Pacific cables are read, with no cause. **Fix:** `L1763` gains the Foreign Office's review of the year, which cannot explain how surely Thalassia moved in the spring; Thalassia confirms nothing (`L2043`).

## Prose and integration

- **R9.** The ninety-day standby was told on both `L1709` and `L1756`; `L1761`'s new opening repeated `L1723`'s month and canon's own "zone was closed weeks before". **Fix:** standby on `L1709` only; `L1761` opens "In mid-October 1927,".
- **R10.** Victoria's line *"not the end of secrecy, only its renewal"* is the "not X, but Y" epigram the author has asked to remove. **Fix:** *"that he has opened her seal only to set another, and that she will not live to see it opened."*
- **R11.** The Irish paragraph called itself "a fourth, quieter weight" before `L1761` names the three prongs, and had no visible effect on the outcome. **Fix:** "a quieter weight"; on `L1771` London's one assurance about Ireland is that Pacifica takes no position on Ulster.
- **R12.** Four sources were bare homepages, and s. 2(1) of the Gold Standard Act was described loosely. It gave the Treasury power to raise money for exchange operations within two years after the Act's passing (Royal Assent 13 May 1925), with securities redeemable within two years of issue, so the window closed on 13 May 1927, the day after the Moorgate raid. **Fix:** exact wording in `A3` and checkable links in `## Sources`.

## After Revision 5

- `preflight.py --draft`: 0 errors, 0 warnings.
- All 22 `## B` targets (20 plus the new `L1751` and `L1763`) occur exactly once; applying them to `master_storyline.md` leaves `lint_canon.py` clean.
- R2, R4, R5 and R8 add new matter; a fresh-context review of Revision 5 is the author's call before integration.
