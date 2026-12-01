# Fresh-Context Canon, Logic & Historical Review — `CR-094.md` (Rev. 1)

**Date:** 1 December 2026
**Reviewer:** Fresh-context research audit against `master_storyline.md` (`7088f0f`), `AGENTS.md`, `commitments/data/ledger.toml`, `character_registry.json`, `canon_facts.toml`, and `finance/CR-083-086-workbook.md`.
**Disposition:** All `M1–M6`, `S1–S7`, and `N1–N4` applied in `CR-094.md` revision 2 (1 December 2026, 13:50).

**Checks passed cleanly:** All four Protected Intents untouched; 1932 narrative horizon respected (save `Fact changes` death years in S7); zero Pacifican gun-running or coercive annexation; `L1953` 10° S non-basing zone respected; `CR-083` Caledonia and `CR-084` Sulawesi nickel reconciled cleanly; registry IDs verified (`CT-KAIULANI-CLEGHORN` exact for Princess Kaʻiulani [b. 1875], distinct from `CT-KAIULANI` = Victoria Kamāmalu [b. 1838]; `CT-MARIE-CURIE`, `CT-EDVARD-BENES`, `CT-MAURICE-JANIN` match verbatim; zero ID collisions across all 11 new entries, `434 → 445` exact); exact ages/dates verified for Marie Curie (64), Irène (34), Frédéric (32), Langevin (60) in Aug 1932, Clemenceau (1885 Radical leader vs. 1919 Premier), Briand (d. 7 March 1932), Herriot (3 June 1932), Poincaré gold (`76–80B fr.` at `25.52 fr/$` ≈ `$2.98–3.13B`), and French steel/Alsace-Lorraine census math.

## 1. Must-Fix Errors (M1–M6)

- **M1 — Direct canon contradiction on Daniel Vance at Keelung (`A1` vs. `CR-091` / `CT-VANCE-SURVEYOR`).** In spring 1885 Daniel Vance is an enlisted private under Sergeant Hyrum Madsen (`CT-HYRUM-MADSEN`), not commanding a company. *Fixed in Rev 2:* `"a licensed Pacific Company guard detachment (in which young Daniel Vance serves under Sergeant Hyrum Madsen)"`.
- **M2 — Arithmetic collision with `finance/CR-083-086-workbook.md` Entente Treasury war-debt ceiling (`$2,023.3m` total; UK `$1,214m`, leaving `$809m` for France + Russia + Italy + Belgium combined).** Giving France `$0.90B` Treasury debt exceeded the `$2.02B` workbook total. *Fixed in Rev 2:* France's funded **Treasury** war-debt book recalibrated to **`~$0.58B`** (`~$23M/yr` over 62 years, proportional to Britain's schedule and leaving `~$229m` inside the `$809m` remainder for Belgium/Italy/residual Treasury claims), while noting France's additional Pacifican wartime borrowing sat in the private savers' tranche (`L1435`).
- **M3 — Silent `[PROPOSED]` promotions and `[MODEL]` label-scope leaks in `A7`.** Split `A7 #7` labels (Paribas inquiries and funded-annuity resumption moved to `**[PROPOSED — CR-094]**`); changed `A7 #3` opening to `"Pacifica's bloodless stand at Keelung"` so `L928` (`[PROPOSED]`) is not silently promoted; restored `**[APPROVED — CR-094]**` after the closing em-dash in `A7 #6` and `**[PROPOSED — CR-094]**` after the closing em-dash in `A7 #5`.
- **M4 — Emperor Hàm Nghi's age off by one year (born 3 August 1871).** On 5 July 1885 he was **13** (nearly 14); on 1 August 1932 he is **60** (turning 61 on 3 August). *Fixed throughout Rev 2.*
- **M5 — Self-triggering forbidden regexes in `## Fact changes`.** Escaped spaces with `[ ]`: `(?<!no )(?<!without an )Indochinese[ ]Communist[ ]Party` and `(?:French[ ]Tonkin|French[ ]Annam|Governor-General[ ]of[ ]Indochina)`.
- **M6 — 1885 Keelung chronology vs. `L804`/`L879` + Courbet's death (11 June 1885).** Ordered accurately: Soberanes's squadron holds station off Formosa (`L806`); after Lạng Sơn (28 March) and Clemenceau's toppling of Ferry (30 March), Pacifica lands its strictly neutral Keelung coal guard in spring 1885 (`L804`, `L879`), stripping France's Formosan bargaining hostage during April–June talks; compounded by **Admiral Courbet's death on 11 June 1885**, Beijing stalls Tientsin into the 5 July Huế ambush and *Cần Vương*, tipping the 24 December 1885 Chamber vote.

## 2. Substantive Sharpenings (S1–S7)

- **S1 — Hoover Moratorium expiry (30 June 1932) vs. 15 December 1932 instalment (`CR-084` L188):** Added that France's suspended 1931–32 annuity is re-amortized across the remaining schedule, so regular cash service resumes on 15 December 1932 without default at Thalassia.
- **S2 — Integrate `L1742` (`CR-055`, Works' 1930 Norsk Hydro contract):** Cited `L1742` directly—showing why Paribas's founding shareholding in Norsk Hydro gives Paris board-level leverage in summer 1932 to inquire after uncontracted surplus or expanded electrolytic capacity at Rjukan.
- **S3 — Include Đại Nam's absence from Thalassia in `A7 #6`:** Added one clause explaining that because Paris refuses to sit beside Huế while Huế claims Cochinchina, Đại Nam remains outside the 1932 Thalassia conference beside Siam.
- **S4 — Refine New Caledonia Yaté hydro chronology:** Phrased as re-equipping and expanding the 1927 Yaté hydroelectric plant and Doniambo electric furnaces on Pacifican 60 Hz equipment during the 1930 Calédonickel merger.
- **S5 — Tighten two factual phrasings in `A7`:** Changed Cochinchina in `A7 #6` to `"nearly five million people—overwhelmingly Vietnamese—"` (accounting for Hoa/Khmer Krom/Cham/settlers) and `"forging"` in `A7 #2` to `"deepening"`.
- **S6 — Correct two small phrasings (`E` Janin note; `A1` `"poor republic"`):** Janin's note now specifies France drawing the Czechoslovak Legion's payroll from Pacifican credit; `A1` now says `"a small-navy republic's asymmetric maritime lever"`.
- **S7 — Omit post-1932 OTL `"died"` years in `Fact changes` + complete `B. Impact notes`:** Removed `"died"` from `Fact changes` for all 7 figures still living in August 1932 (Poincaré, Herriot, Irène, Frédéric, Langevin, Hàm Nghi, Phan Bội Châu), keeping `"died"` only for Lesseps (1894), Ferry (1893), Clemenceau (1929), and Briand (March 1932). Added `CR-086.md` L463 (Herriot registration note) and companion files (`character_registry.json`, `character_bible.md`, `canon_facts.toml`, `commitments/data/ledger.toml`, `historical_background.md`) to `## B. Impact notes`.

## 3. Minor Polish (N1–N4)

- **N1:** Set Piece #3 reworded from `"took Tonkin"` to `"cost France Tonkin"`.
- **N2:** `A7 #4` separates February 1889 liquidation from the November 1892 political Panama Scandal (`"ruining hundreds of thousands of French smallholders and feeding the Panama Scandal"`).
- **N3:** Added Poincaré parity (`25.52 fr/$`) to the `A4` gold-reserve row.
- **N4:** Kept `C-1848-UK-DECLARATION` ledger note strictly focused on the 1849 California accession alongside Honolulu's 1849–51 gunboat friction.
