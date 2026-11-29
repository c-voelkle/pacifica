# Fresh-Context Canon & Literary Review — `CR-092.md` (Revision 4)

**Reviewed:** 29 November 2026 (independent fresh-context reviewer; candidate text `CR-092.md` revision 4 at commit `eac7a15`, checked against `master_storyline.md`, `character_bible.md`, `character_registry.json`, `canon_facts.toml`, `CR-074.md`, `CR-072-party.md`, `CR-TEMPLATE.md`, `preflight.py`, `AGENTS.md`, and historical sources for Curtis Iaukea, Charles de Varigny, and February–May 1904 Unsan).
**Author disposition (29 November 2026, 10:51):** `"B1: recommended fix approved / B2: 1 approved, 2 approved / B3: 1 approved, 2 approved, 3 approved / B4: all fixes approved / B5: all fixes approved, use Pakchon / All sharpenings S1-S7 approved. Fold into Revision 5 and save the review file alongside it on the draft branch."` All findings below are worked into `CR-092.md` revision 5.

## Verdict
**Ready with revisions** *(five blocking findings and seven substantive sharpenings identified in Revision 4, all resolved in Revision 5)*.

`CR-092` has a strong conceptual spine: the horizontal **Bench/Examined vs. Field/Company** agon crossed with `CR-082`'s vertical **Sufficer vs. Provisioner** axis gives *Pacifica* a genuinely non-Atlantic political geometry; rejecting *"the tested"* and upward/downward-mobility framing makes the realm's meritocracy sharper; **Colonel Curtis Piʻehu Iaukea** is an inspired historical **Chiron** for Julian; the **Belbin triad** cleanly differentiates Julian from Elias and Victoria; the **three-beat Unsan trial** avoids boy-genius clichés by letting Julian make a real mistake at the bridge, bleed silently at the culvert, and read unspoken incentives at Taracol; and `A5` tracks Pacifica's 1888–1932 constitutional arc with real institutional teeth.

However, **five blocking issues (`B1`–`B5`)** prevented Revision 4 from merging standalone onto `main` as written — unmerged companion-CR character/plot contamination contradicting `main`'s current Vance/Altai canon while claiming `## Canon tensions: none`; unreconciled `CR-074` statutory and seasonal contradictions in Julian's Unsan year; biographical/historical errors in Curtis Iaukea's career (including an impossible age-12 clerkship under Charles de Varigny and OTL Hawaiian-regime leakage); hard mechanical/preflight failures (unanchored `L1017`, missing `add_person` in `## Fact changes`, two nonexistent `CT-*` IDs); and factual/quadrant misplacements across `A2`, `A4`, and `A5`.

---

## Blocking Findings (`B1`–`B5`)

### `B1` — Broken Standalone-Merge Claim, Companion-CR Contamination, & Direct Contradiction with `main` (`CR-092.md` rev 4 L8, L89, L91, L115–120, L228, L263, L271)
`CR-092` asserted at L8 that it **"merges cleanly onto `main` (`f16add5`, after `CR-090`) without waiting on any unwritten CR"** and declared `## Canon tensions: none` (L271), while importing unmerged companion-CR characters, role swaps, and plot rewrites contradicting `main`:
- **Nonexistent / unmerged names in `A2` (`L89`, `L91`):** L89 listed `"1915 Polytechnic Chief"` as a separate pure-Bench figure, and L91 listed **`Daniel Vance`** and **`Jack Vance`** in `Sufficer × Field` — neither name exists anywhere on `main`, where `CT-MARCUS-III` *is* the 1915 Polytechnic Chief (`L979`, `L1300`, `L1366`).
- **Registry contradiction (`L263`):** `## E Registry` anchored `CT-VANCE-SURVEYOR` and `CT-MARCUS-III` in `Sufficer × Field`, contradicting `main`.
- **Altai & 1931 plot rewrite contradicting `L1533`, `L1810`, and `CR-074` D-14 (`L115–120`):** `A3` items 4–5 described 1921 Altai as a Suzhou-Article handover and 1931 as a Bench Chief + Company Captain pair, whereas `main` holds `L1533` (gas, `OPEN-018-18`), `L1810` (Vance alone), and `CR-074` D-14 (Siberian line-guard companies explicitly deferred).
- **Approved fix (applied in rev 5):** Strip all unmerged companion-CR specifics (`Daniel Vance`, `Jack Vance`, `1915 Polytechnic Chief`, `CT-VANCE-SURVEYOR`/`CT-MARCUS-III` quadrant assignment, and Suzhou-handover Altai wording) from `CR-092`, framing `A3` structurally around the two-stamp bridge vacuum + falsified Office of Public Measures return (`L1535`–`L1537`) and leaving `OPEN-018-18` and `CR-074` D-14 open for the companion CR.

### `B2` — Unreconciled `CR-074` Statutory & Seasonal Clashes in Julian's Unsan Year (`CR-092.md` rev 4 L6, L151–156, L160, L163, L230, L290)
1. **One-year engagement & skipped Sacramento school vs. `CR-074` D5/E3/F4/D11:** Capitulation companies require 1 year at Sacramento (`D5`) and a 5-year engagement (`E3`), whereas **`CR-074` F4** classifies Unsan as a **licensed venture's guard (`D11`)**.
   - *Approved fix (applied in rev 5):* Place "Private David Kahale" lawfully on a **`D11` 12-month technical/surveyor-clerk guard contract** (pay, no Land Fund warrant, lawfully skipping Sacramento on Carquinez surveying credentials), while noting (`PROPOSED`) that the concession's core guard is staffed by contracted five-year veterans and detached Philippine-company guards.
2. **Age-18 threshold (`CR-074` D4) & winter-before-April season bug:** Dating Unsan `April 1904 – spring 1905` contradicted curbing a winter camp-fever outbreak *before* the April 1904 Cossack raid.
   - *Approved fix (applied in rev 5):* Anchor (`PROPOSED`) a **January 1886 birth** (lawfully 18 before sailing) and start Julian's Unsan tour in **late winter (February 1904 – February/March 1905)** so the late-winter fever curb and bunkhouse rapport precede April 1904.

### `B3` — Historical & Canonical Errors in Curtis Iaukea's Biography (`CR-092.md` rev 4 L144, L146, L155, L157, L265, L304–305)
1. **Impossible age-12 clerkship under Charles de Varigny:** Varigny departed Honolulu in July 1868 (resigning Nov 1869) when Iaukea (born 13 December 1855) was twelve. *Approved fix (rev 5):* Have Iaukea enter Victoria's Foreign Office / court secretariat ~1879–80 and master **Varigny's archived French dispatches and 1869 Russian treaty papers**.
2. **Wrong coronation city & Tokyo year:** Alexander III was crowned in **Moscow** (May 1883, with diplomatic talks in St. Petersburg), and Iaukea's Meiji Tokyo mission was **spring 1884** (not 1883). *Approved fix (rev 5).*
3. **OTL regime leakage & Confederation accreditation bridge:** Remove *"served four mutually hostile regimes"* from in-world `A4.2` prose (keep in `## Sources` as OTL context) and bridge Iaukea's 1883–84 missions cleanly onto `L850` (accredited on the Confederation's behalf as Victoria's court envoy, like Kalākaua in 1881, reopening court channels to Moscow/St. Petersburg five years after 1878 Vladivostok and following up the 1881 Tokyo emigration convention). *Approved fix (rev 5).*

### `B4` — Preflight Failures, Missing `## Fact changes`, & Two Invalid `CT-*` IDs (`CR-092.md` rev 4 L8–9, L177, L215, L261–262, L265, L275–277, L309)
- **Unanchored `L1017`:** Fixed in rev 5 (`L1017 ("posted from outside by the Office, in rotation")`).
- **Missing `## Fact changes` JSON:** Added in rev 5 (`add_person` for `CT-CURTIS-IAUKEA`, `add_event` for `julian-unsan-year`, `add_forbidden` guarding against calling only the Polytechnic *"the tested"*).
- **Invalid registry IDs:** Fixed `CT-HERBERT-HOOVER` → `CT-HOOVER` and `CT-EDWARD-DOHENY` → `CT-DOHENY`.
- **Standalone bare CR warning:** Removed bare sibling CR number outside the verbatim author quote.

### `B5` — Factual & Quadrant Misplacements in `A2`, `A4`, and `A5` + R1/R2 Scope Hygiene (`CR-092.md` rev 4 L5–9, L89–91, L124, L147, L157, L204, L261–263, L290–293)
- **`A5` (`L204`):** Removed `"or medicine"` (Article II at `L1828`/`L1932` covers strictly food, its means, and open passage).
- **`A4.3` (`L157`):** Replaced `"Pukchin"` (an OCMC mining camp *inside* Unsan) with **`Pakchon`** (outside the concession wire).
- **Four quadrant moves (`A2`/`## E`):** Moved **Silas Pruett (`CT-SILAS-CLAIMANT`)** to `Sufficer × Field`; reframed **William T. Sherman (`CT-SHERMAN`)** as an early **two-stamp / constitutional-restraint bridge** (`L869`); moved **William Ralston (`CT-RALSTON`)** to `Provisioner × Field`; paired the **Reserve Bank** (`L1616`, `L1771`) beside the **Office of Public Measures** as a **constitutional referee / monetary brake** leaning `Sufficer × Bench`.
- **R1/R2 tags:** Updated `D-7` to `APPROVED in shape (29 Nov 2026, 10:23)` and tagged newly added `A4` bridges (`PROPOSED` Jan 1886 birth, `D11` contract bridge, `L850` Iaukea accreditation, Pacheco cameo).

---

## Substantive Findings (`S1`–`S7`) — All Approved & Applied in Revision 5

- **`S1` (Purge Belbin acronyms & anachronistic jargon from prose/storyline):** Confined Belbin role codes strictly to `A4.1` (and off-page `character_bible.md` design notes); rewrote `A4.3`–`A5` and `## B` in plain historical prose; replaced anachronistic *kūki wo yomu* / corporate *nemawashi* / "Russian curve" with period-appropriate 1904 Meiji terms (***sasshi*** 察し / ***haragei*** 腹芸 / quiet back-channel walk) and St. Petersburg's bargaining habit.
- **`S2` (`A5` precision):** Clarified that 1910–11's county oligarchies were the Prosperity Party's *own* older Examined cadre hardened into cliques (`L1335`); included Victoria's full 1921 chain (`L1535`: 1920 atomic seal refusal + 1919 Siberian grain minute + Altai); added the Senate's **1931 second refusal** (Gulf parity count, `L1112`, `L1856`) before February 1932's third refusal.
- **`S3` ("David Kahale" disclosure arc):** Reconciled `L151` and `L167`—strictly sealed in 1904–07, becoming an un-gazetted open secret across Sacramento and the Companies after Julian's November 1907 accession.
- **`S4` (Timber-yard rank protocol & gossip realism):** Added the **Taracol Captain's** perimeter-drainage escort instruction giving the Colonel a dignified 1904 pretext to lag two paces behind his aides; softened *"three hundred idle ox-carts"* to *"scores of idle ox-carts."*
- **`S5` (Two-stamp precision in `A1`):** Added Unsan to Julian's `A1` line and anchored **Keawe's** Field stamp to his canonical **1915–18 enlisted Navy fireman convoy service** (`L1725`).
- **`S6`–`S7` (Anti-brochure nuance & cadre evolution):** Preserved Raised Companies' plurality (`CR-074` I7), the Prosperity Party's one-party costs (`L1011`), the Examined cadre's Regency Sufficer phase before tilting Provisioner post-1908, Hawaii's unreversed 1876 Supreme Court judgment (`L826`), and Caledonia's Vancouver/Island resentment (`L1860`).

---

## Minor Findings (`M1`–`M7`) & Set-Piece Polish — All Applied in Revision 5

- `M1`: Added `L1227` alongside `L2045` in `## B` to close both open markers on Julian's early life.
- `M2`: Added the non-storyline integration file checklist under `## B` (`character_registry.json` `408 -> 409`, `character_bible.md`, `canon_facts.toml`, `change_requests.json`, `historical_background.md`, `AGENTS.md`).
- `M3`: Clarified Harlan Tate is aged sixty-six in July 1932 (`L1838`), retiring at sixty-eight in 1934.
- `M4`: Aligned all six `A2` character IDs (`CT-EUGENE-HILGARD`, `CT-KATE-BRANDEGEE`, `CT-JOHN-WIDTSOE`, `CT-ELWOOD-MEAD`, `CT-CROCKER`, `CT-HUNTINGTON`) into `## E Registry`.
- `M5`: Added concrete source URLs/references under `## Sources`.
- `M6`–`M7`: Preserved verbatim author quote cleanly and verified `CR-074.md` line references.
- **Set Pieces:** Added `CR-076`'s earned cup (`L889`/`L1034`) to Set Piece 1; anchored Set Piece 3 to `main`'s Tomsk/Altai rumours (`L1533`/`L1541`); anchored Set Piece 4 to c. 1928–29 (Kahekili aged 12–13); updated Set Piece 5 for February 1904 arrival, *sasshi*/*haragei*, Pakchon, and the Captain's drainage-walk pretext; and sharpened Set Piece 7 so Tate stays unconvinced (abstaining in 1928 and returning in 1932 for the 65% cap).
