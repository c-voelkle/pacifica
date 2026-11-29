# Second Fresh-Context Canon & Integration-Readiness Review — `CR-092.md` (Revision 7)

**Reviewed:** 29 November 2026 (independent second fresh-context reviewer; candidate text `CR-092.md` revision 7 at commit `c492fa9`, rebased onto `origin/main` `23930af` after `CR-090-R1`, checked against `master_storyline.md`, `character_bible.md`, `character_registry.json`, `canon_facts.toml`, `CR-074.md`, `AGENTS.md`, `preflight.py`, `cr_facts.py`, `lint_canon.py`, `CR-092-review.md`, and `CR-090-review-2.md`).
**Author disposition (29 November 2026, 12:02):** `"I approve P1-P4 plus the scene details and the minor tweaks for Revision 8. Save the review file along side it and push the branch."` All findings below are worked into `CR-092.md` revision 8.

## Verdict
**Ready after tiny pre-integration patch** *(four surgical pre-integration fixes `P1`–`P4` plus three minor polish tweaks; all applied in Revision 8 — `CR-092` is now ready to integrate onto `main`).*

Revision 7 cleanly resolved all five prior blockers (`B1`–`B5`): every cited storyline line was renumbered and verified against `23930af` within `±1` line; `A3` is strictly event-agnostic on the 1921 Altai mechanism and merges cleanly in either order with the companion character CR; `CR-074` D11, the January 1886 birth / February 1904 start, Curtis Iaukea's 1879–84 biography, the Tokyo Colonel cut, `A5`'s reference-only scope, and all `CT-*` registry IDs (`408 -> 409`) checked out cleanly; and zero existing `canon_facts.toml` forbidden rules fired.

---

## Pre-Integration Blockers (`P1`–`P4`) — All Approved & Applied in Revision 8

### `P1` — Sealed-Dossier Contradiction & Climax Logic Hole (`A3.4`, Set Piece 3 vs. `A4.3`)
- **Defect in rev 7:** `A4.3` stated only Victoria, Soberanes, and the Companies Office commissioner hold the **sealed cross-reference**, yet `A3.4` and Set Piece 3 had Harlan Tate's floor-men *"dig into the sealed 1904 dossier"* — contradicting `A4.3` and weakening the climax (if Tate already held the sealed Crown cross-reference proving Kahale = Julian, the Coach-Sergeant's silence would not stop him).
- **Applied fix (rev 8):** Keep the **Crown's 1904–07 identity cross-reference sealed** and out of Tate's reach; Tate's men lawfully pull the **public 1904 Companies Office muster/pay roll** (`CR-074` D2: *"Private David Kahale, age 20, Hilo, 12-month surveyor-clerk contract"*) beside the 1904 court gazette. Without the Coach-Sergeant's public eyewitness attestation confirming Kahale was Julian, Tate has only barracks gossip plus an unauthenticated Siberian sheet and cannot carry Open-Company veterans in January 1922.

### `P2` — `L1372` Senate Season Clash & 1922 Travel Physics (`A3.4`, Set Piece 3)
- **Defect in rev 7:** `master_storyline.md` `L1372` sets the chambers' Season as **October to March at Thalassia (Oʻahu)** (not "opening" in January), and `L6` mentioned *"flying/"* to Sacramento (no transpacific flights in Jan 1922, and a Honolulu–San Francisco steamer takes ~5–6 days).
- **Applied fix (rev 8):** Cut `"flying/"`; anchor `L1372 ("chambers' Season runs October to March")` and `L834 ("San Francisco–Oʻahu cable opens in 1879")`; specify **"48 hours before the Senate reconvenes at Thalassia after its New Year recess"** while Julian is **already on the California coast** (on post-Harbin / mainland business) and takes the train up to Sacramento before Tate's caucus can cable the Sergeant's sworn statement over the Oʻahu wire to Thalassia.

### `P3` — Real `lint_canon.py` Age False-Positive on `L173` & Dead/Over-Broad `julian-unsan-year` Regexes (`## Fact changes`)
- **Defect in rev 7:** Putting `"Iaukea"` and `"an eighteen-year-old"` in the same sentence without an inline year caused `lint_canon.py` (`cr_facts.py preview`) to check `18` against Iaukea in `1883`; and both `julian-unsan-year` patterns missed `CR-092.md`'s own prose while risking false matches on later years.
- **Applied fix (rev 8):** Replaced `"asking an eighteen-year-old"` with **`"asking a teenage clerk"`**; tightened both `julian-unsan-year` event patterns under `## Fact changes` to require explicit date cues while matching `L7` and `L209` (`1904`) cleanly.

### `P4` — Author's *"Prince's Year"* Calibration & R1/R2 Approval Sign-Off (`A1`, `A3.4`, `A4.3`, `D-8`)
- **Applied calibration (rev 8):** Explicitly bounded *"the prince's year"* across `A1`, `A3.4`, and `A4.3` — sneers at Julian's courage or non-Company contract can only go so far because what he did under fire at the culvert was unimpeachably real, **Elias Thorne himself was never a Company man**, and the Field stamp never requires a five-year Company warrant. Where *"the prince's year"* actually draws blood in January 1922 is **doctoring public rolls** — pairing 1904's false roll entry (`"David Kahale, age 20"` beside a false court gazette) with 1921's falsified Office return to argue the Crown treats public registers as conveniences.
- **Approval hygiene (rev 8):** Recorded explicit author sign-off (`29 Nov 2026, 12:02`) on `P1`–`P4` and all newly drafted Revision 7–8 scene details (post-New-Year-recess 48-hour clock with Julian on the California coast, public 1904 muster roll pairing, Coach-Sergeant resigning his Sacramento chair, Calamba comrade's annual letters stopping in 1922, and the failed Korean-miner dry-house rescue behind Julian's forearm burn scar), updating `D-1`–`D-8` accordingly.

---

## Non-Blocking Polish Notes — All Applied in Revision 8

1. **Sherman & Kiyotada phrasing (`A1`, `## E`):** Adjusted Sherman to *"West Point professional and wartime Inspector-General"* (no Union field commands in Pacifica) and `## E` to *"regular naval/military service (including combat command)"*.
2. **Strict `CR-074` D-14 neutrality (`A4.3`):** Softened *"Manila's returning guards"* → **"returning company men in Manila"**.
3. **Surgical `## B` anchor polish:** Added `L834`, `L1372`, and `L1546` (`"By 1922 the settlement has become a standing alliance"`) to `A3`, and listed `L1272`, `L1274`, `L1278`, `L1282` explicitly instead of `L1272`–`L1282`.
4. **Expected benign preflight warning:** `preflight.py --draft` emits one benign warning for `CR-091` appearing inside the verbatim author quotes (`## The author's request`), which is non-blocking since `CR-092` prose has zero `CR-091` dependency.
