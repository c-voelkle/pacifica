# CR-091-review-2 — Second Fresh-Context Integration-Readiness Review (Revision 6)

**Date:** 29 November 2026
**Reviewed:** `CR-091.md` (Revision 6) against `origin/main` `23930af` (`master_storyline.md` 2,101 lines, `character_bible.md` 2,497 lines, `character_registry.json` 408 dossiers, `canon_facts.toml`, `commitments/data/ledger.toml`, `AGENTS.md`, `CR-022.md`, `CR-029.md`, `CR-036.md`, `CR-074.md`, `preflight.py`, `cr_facts.py`, `lint_canon.py`, and `CR-091-review.md`).
**Author disposition (29 November 2026, 17:59 & 18:15):** Approved `B1`, `B3`, and `P1`–`P4`; revised `B2` to a real combat wound in a Formosa Strait Customs preventive-launch boarding firefight (`CR-074` C6); and rebuilt **Paz Dizon de Vance** (`CT-PAZ-DIZON`) as a fiery, folk-Catholic Cavite Puerto waterfront *carinderia* daughter who gives Jack his hot blood and splits the 1921 kitchen table by weeping for her son and telling him he did right to come home alive. All items folded into **CR-091 Revision 7**.

---

## Verdict
**READY FOR INTEGRATION WITH MINOR POLISH**

Revision 6 is structurally sound, dramatically sharp, standalone-mergeable onto `23930af`, and cleanly closes Review 1. A cold audit of Revision 6's new material and a full-repo `Vance`/`Altai`/`key` sweep caught three small pre-merge blockers (`B1`–`B3`) plus four quick polish catches (`P1`–`P4`), all requiring no structural rework and no third review pass once patched.

---

## Review 1 Closure Audit (`B1`–`B6`, `S1`–`S7`, `M1`–`M8`)
- **`B1` (missed 1915–27 atomic-key/Five/1919 lines & broken clauses):** Closed for all six lines named in Review 1 (`L75`, `L979`, `L1300`, `L1408`, `L1504`, `L1670`) and all seven clause rewrites. Remaining unflagged sweep hits in `L63`, `AGENTS.md`, and `character_bible.md` captured in `B3` and `P2` below.
- **`B2` (Daniel's 1885–1914 chronology & `CR-074`/`CR-042`):** Closed for chronology, prior-service re-engagement, Sacramento conversion course, Korea 1889–94, and unarmed Huludao 1910–14. One leftover clause on his 1885 Keelung wound contradicted `CR-074` C5 neutrality (captured in `B2` below).
- **`B3` (North Borneo OTL leak & Jambongan/Palatan):** Fully closed.
- **`B4` (Huludao 1931 unarmed Trust superintendent):** Fully closed (`L1338`, `L1541`, `L1944`, `CR-074` D10).
- **`B5` (`lint_canon.py` `[death]` hits, `Tension 1` regex, `born_approx`):** Fully closed. Zero `[age]`, `[death]`, or `[forbidden]` false positives.
- **`B6` (Set Pieces 2, 3, 5 chronology/actors/geography):** Fully closed.
- **`S1`–`S7` & `M1`–`M8`:** All closed.

---

## Blockers (All Resolved in Revision 7)

### `B1` — Philippines Ruled as a Dependency Until **1907**, Not **1887** (`CR-091.md` L95)
- **Defect:** Revision 6 L95 stated *"ruled as a dependency until 1887."* Under `master_storyline.md` `L35`, `L776`, and `L1278`, the Philippines was a confederal dependency until 1887 and remained a **dependency of the Crown under the Regent until December 1907** (so the August 1896 Tondo–Cavite rising occurred while it was still a dependency).
- **Resolution (Rev 7):** Fixed to `"dependency until 1907"` anchored to `L35` and `L1278`.

### `B2` — Daniel Vance's 1885 Keelung Wound Contradicted `CR-074` C5 Neutrality (`CR-091.md` L89)
- **Defect:** Revision 6 L89 gave Daniel *"a French shell-splinter scar on his shoulder"* at Keelung in spring 1885, whereas `CR-074` C5 (line 108) establishes that the Keelung company landed after Ferry's fall while Pacifica was neutral and held no line the French attacked.
- **Resolution (Rev 7, per author's request for a real combat scar):** After guarding the restored Keelung coal works (`CR-074` C5, spring 1885), Daniel rotates onto an armed **Customs preventive launch in the Formosa Strait (`CR-074` C6)** and takes a real combat wound—a smuggler's rifle ball across his shoulder—during a night boarding firefight with armed coast smugglers/pirates, before being put ashore across the Luzon Strait at **Cavite Puerto**.

### `B3` — Mis-Mapped `AGENTS.md` L96 + Four Missed Integration Targets
- **Defect:**
  1. `AGENTS.md` L96 (`"Vance holds the Volga bridge at Zelenodolsk in June 1919"`) stays **Jack Vance** (only L100 becomes Jack Vance's father Daniel Vance, and L108 changes `"Vance"` → **Martin Lee**).
  2. Missed `AGENTS.md` L47 (retired `Marcus I, II, III` generations) and L164 (`CR-086` summer-1932 nuclear key → **Martin Lee**; Jack Vance's May 1932 death settled).
  3. Missed `master_storyline.md` `L63` (`CR-044 integration`: `"Vance's hour with Kolchak"` → **Martin Lee**; `"Vance's father, a railway surveyor"` → **Jack Vance's father, Daniel Vance**).
  4. Missed `CT-KIYOSHI` (`character_bible.md` line 418 & `character_registry.json`: `"leaves the Siberian line to Vance"` → **Martin Lee**; `"Vance's father"` → **Daniel Vance**).
- **Resolution (Rev 7):** All four added and `AGENTS.md` checklist corrected in `## B` and `## E`.

---

## Polish Catches (All Resolved in Revision 7)

- **`P1` — Soledad Escobar's 1852 land law wording:** Replaced `"bilingual land-commission titles"` with `"bilingual 1852 public-register and Land Fund titles"` (`L326`, where married women keep their own property under the Mexican rule).
- **`P2` — Remaining stale integration-checklist targets:** Added `master_storyline.md` `L57` (clarify Jack Vance) and `L2061` (clear stale Vance qualification), `character_bible.md` lines 15, 729–734, 756, 775, and 905, `character_registry.json` `CT-MARCUS-II` plus explicit removal of the three stale `CT-MARCUS-III` links (`proposed_grandson_of CT-MARCUS-I`, `proposed_protege CT-SOBERANES`, `proposed_foster_brother CT-JULIAN`) and locking `CT-CALEB`/`CT-MARCUS-I` as `brother`, and `commitments/data/ledger.toml` `C-1932-ARTICLE-I`'s stale open note.
- **`P3` — Daniel's Donner Pass witness phrasing (`L1976` / `L959`):** Stated explicitly in `A2.2` and `## B` that Daniel was present in the room at Donner Pass and bound by Caleb's *"Don't give it"* silence (`L959`), reconciling `L1976` cleanly with `L959`.
- **`P4` & Author's Character Rebuild — Paz Dizon de Vance (`CT-PAZ-DIZON`):** Resolved birthplace cleanly to **San Roque / Cavite Puerto** (with Binondo *mestizo de sangley* commercial kin) and rebuilt Paz away from the progressive healthcare/ledger archetype into a fiery, folk-Catholic (*Nuestra Señora de la Soledad de Porta Vaga*) waterfront *carinderia* daughter—the source of Jack's hot blood and the one soul who weeps for him and tells him he did right at the split 1921 kitchen table, paid off tragically when his coffin returns from Huludao in May 1932.

---

## Verification Notes (Mechanical, `preflight.py`, & `lint_canon.py` — ALL PASS)
- **Martin Lee rename & alias safety:** Zero stray `Kwong` mentions in narrative/checklists; `["Martin Lee", "Lee Ming-tat"]` has zero collision with Robert E. Lee, Fitzhugh Lee, John D. Lee, or Lee Kum Sheung.
- **Chronology & canon alignment:** All ages verified across 1828–1932; no canon contradiction with Caleb having a surviving wife in Oct 1887 (`L959`, `CT-CALEB`, `CR-022`); Keelung/Formosa Strait → Cavite Puerto drop-off is geographically sound; Hispanicized married naming (*Soledad Escobar de Vance*, *Paz Dizon de Vance*) is period-authentic.
- **`preflight.py` / `cr_facts.py` / `lint_canon.py`:** All required headings and ledger subheadings exact; all `L###` citations anchored and verified against `23930af`; all 8 `add_person`, 1 `add_event`, and 1 `add_forbidden` conform strictly to schema; `408 -> 414` registry count exact; zero Belbin leakage into `## B` or `## C`.
