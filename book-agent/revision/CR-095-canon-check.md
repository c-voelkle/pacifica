# Fresh-Context Canon, Historical & Structural Review of `CR-095.md` (Revision 2)

Reviewed `book-agent/revision/CR-095.md` (branch `draft/cr-095`) against `master_storyline.md`, `CR-043.md`, `CR-086.md`, `CR-094.md`, `canon_facts.toml`, `character_bible.md`, `AGENTS.md`, `commitments/data/ledger.toml`, `commitments/ledger.py`, `cr_facts.py`, `lint_canon.py`, and `preflight.py`, plus independent historical/geographical verification.

**Bottom line:** The strategic architecture is strong and aligns well with `CR-043`, `CR-050/051`, `CR-086`, `CR-091`, and `CR-094`. None of the 7 `A7` edits breaks any existing `ledger.toml` verbatim quote, and all 50+ `L####` citation anchors match `master_storyline.md`. Nine Must-fixes (`M1`–`M9`), nine Should-fixes (`S1`–`S9`), and four prose polishes (`N1`–`N4`) should be resolved before integration.

## Must-fix (M1–M9)

- **M1. Duplicate commitment ID (`C-1932-DE-DEBT-SETTLEMENT` vs. existing `C-1932-GERMAN-DEBT`) & wrong party (`PAC` vs. `SANFRANCISCO`):** `ledger.toml` L4422–4439 already has `C-1932-GERMAN-DEBT` (`parties = ["DE", "US"]`). Private San Francisco houses use party `SANFRANCISCO`, not `PAC` (`L1947`). Remove `C-1932-DE-DEBT-SETTLEMENT` and amend `C-1932-GERMAN-DEBT` instead.
- **M2. `ledger.py check` status mismatch on `C-1932-IT-ACCESSION` + ledger list completeness:** `C-1932-IT-ACCESSION` declares `status = "PROPOSED"`, but its `A7 #6` anchor sits under `APPROVED`; align status. Split `C-1932-FINAL-ACT` & `C-1932-ARTICLE-I` onto separate bullets (`preflight.py` `BULLET_ID` parses one ID per bullet). Add `C-1919-NAVAL-LIMITS` (party `IT`), `C-1922-STANDING-ALLIANCE`, and `C-1932-ARTICLE-II` to `### Amended commitments`.
- **M3. Canon naming (`CR-039`) & border (`CR-041`/`CR-047`) violations:** `A7 #6` uses "Vladivostok, Sakhalin" instead of canonical `Urajio, Karafuto` (`AGENTS.md` L92). `A6` Federal Russia row lists `Baku` (independent Azerbaijan under `L1583`); use `Grozny, Maikop, Emba`.
- **M4. `A7 #2` insertion at `L1455` scrambles 1918 chronology and duplicates Salonika & the armistice:** Split `A7 #2` across `L1455` — Spring 1918 Amiens/Lys + oil/logistics exhaustion before `"Without a Union army the front reaches deadlock."`, and the deeper armistice line / fewer French chips / Hoover's food lever at the end of `L1455` (cutting the duplicate Salonika mention).
- **M5. Rail geography error (`Linz–Pyhrn–Tauern`):** Pyhrn (Bosruck, from Linz) and Tauern (from Salzburg) are parallel 1901–1909 *Neue Alpenbahnen* crossings converging before Karawanken/Wochein, not sequential legs out of Linz. Fix routing (`Jáchymov → Budweis → Linz → Pyhrn → Karawanken → Wochein → Trieste`, plus `Salzburg → Tauern` parallel branch).
- **M6. May 1915 *Il Parecchio* omits the secret 26 April 1915 Treaty of London:** Date Vienna's Swiss-escrowed immediate Trentino concession to **April 1915** (before Sonnino can close the Treaty of London), followed by Giolitti's >300-deputy May 1915 ratification.
- **M7. Spring 1918 anachronism on Foch:** Foch was not appointed Allied coordinator until Doullens (26 March 1918), five days after Michael opened (21 March); stretch Haig's and Pétain's separate reserves before an Allied command under Foch can assemble a joint reserve.
- **M8. Label discipline leaks in `A7` & `D-3` vs. L305 contradiction:** Reconcile `D-3` vs. L305 on Dahlem/Bothe, and strictly separate `APPROVED` vs. `PROPOSED` spans in `A7 #3`–`#6` to match `D-1`–`D-11`.
- **M9. Out-of-universe (OTL) meta-prose in `A7`:** Rewrite `A7 #1`, `#3`, `#4` purely in-universe (remove OTL references to Caporetto, 600,000 Italian war dead, Fascism, Versailles, Polish Corridor, Comintern, Nazism, "past 1922", and "past 1928" from storyline prose; keep OTL comparisons in `CR-095.md` body and `historical_background.md`).

## Should-fix (S1–S9)

- **S1. `A6` `MODEL` population corrections:** Germany keeping Posen/West Prussia/Danzig/Upper Silesia is **`~68–69M`** (not `~64.0M`); Congress-border Poland without Galicia/Prussian Poland/Kresy is **`~14–16M`** (not `~24–25M`); Federal Russia is **`~110–115M`**.
- **S2. Spring 1918 German logistics:** Add **rubber and horse fodder** alongside oil (`L1451`), and note Bulgaria's September collapse under an Allied Salonika army reinforced by divisions never sent to Italy.
- **S3. Basel–Trieste distance:** Exact segment sum is **`~825 km`** (over 800 km), not `~900 km` (~965 km from Strasbourg).
- **S4. 1920 Bessarabia:** Japan never ratified the 1920 Paris treaty historically and would not sign away Wrangel's Bessarabia in 1920; Romania holds Bessarabia in fact (backed by Paris/London), unrecognized by Moscow and unratified by Pacifica or Japan.
- **S5. `lint_canon.py` safety:** Guard Karl/Wrangel forbidden patterns against `historically`/`hist.` notes; write `"turning forty-five in August 1932"` for Karl.
- **S6. Masaryk's 42,000 legionnaires (`L1494`):** Clarify they are still in Siberia in spring 1919 (sailing home from Urajio), giving diplomatic leverage rather than troops already standing in Bohemia in January 1919.
- **S7. Vienna Radium Institute (`CR-086` L237) & Fergana seal phrasing:** Note Vienna's Institute for Radium Research keeps open radiochemistry lawful under Article I; clarify `"behind its first seal, opened in 1927, and now keeps a second record shut to 1947"`.
- **S8. Historical career notes (`Sources`):** Note Brüning staying in office past May 1932 without Weimar's decree crisis; Bothe remaining at Berlin–Dahlem in 1930–31 (alternate career vs. Giessen); Peirotes as pro-French Socialist mayor whom Ricklin prevails over/accommodates in the 1919 plebiscite.
- **S9. Cross-notes & escrow party:** Add `CR-041.md` and `CR-094.md` to `Section B`, and note `CH` as escrow depositary in `C-1915-PARECCHIO-ACCORD`.

## Nice-to-have / Prose polish (N1–N4)

- **N1.** Split the 270-word `A7 #3` mega-paragraph into two focused paragraphs (Greater Switzerland/Trieste/rail/Basel/Gotthard vs. Vienna's motives/Karl's 1921 Prague coronation).
- **N2.** Trim light AIisms in `A7` (*"not from battlefield rout but..."*, *"locus of Pacifican power"*, *"without becoming German garrisons"*, *"the very twelve-year recovery"*).
- **N3.** Close the Dahlem pile loop explicitly inside `A7 #6` (`L1991`) with one short clause.
- **N4.** Fermi age phrasing in `C #6` verified clean (31 from 29 Sept 1932); all 15 new birth/death years and 10 existing IDs verified exact.


---

# Fresh-Context Canon, Historical & Structural Review of `CR-095.md` (Revision 4)

Reviewed `book-agent/revision/CR-095.md` (Revision 4, commit `ec9aa29`) against `master_storyline.md`, `commitments/data/ledger.toml`, `commitments/ledger.py`, `preflight.py`, `lint_canon.py`, `canon_facts.toml`, `character_registry.json`, `AGENTS.md`, `CR-041.md`, `CR-043.md`, `CR-086.md`, `CR-091.md`, and `CR-094.md`.

**Verdict:** Strong dramatic, historical, and structural redesign; all protected intents, storyline anchors, zero-OTL-leakage checks, historical dates/portfolios, and August 1932 age checks passed. Six Must-fix (`M1`–`M6`), six Should-fix (`S1`–`S6`), and four Nice-to-have (`N1`–`N4`) items applied in **Revision 5**:

## Must-fix (M1–M6)

- **M1. `C-1932-IT-ACCESSION` vs. `ledger.py check` under Option A:** Under Option A, autumn 1932 European outcomes stay out of `master_storyline.md` `§37`, leaving `C-1932-IT-ACCESSION` with no valid `§37` quote. Deferred `C-1932-IT-ACCESSION` to the Coda CR (removed from `B` and `E -> New commitments`, unbackticked in prose, and noted that Coda-only details on amended commitments go strictly into `open` fields on integration).
- **M2. Victoria Kamāmalu's active canonical ID:** Replaced retired provenance alias `CT-VICTORIA-KAMAMALU` with active canonical ID **`CT-KAIULANI`** in `B` and `E -> Registry`.
- **M3. `CT-PAVLO-SKOROPADSKYI` alias collision vs. Danylo Skoropadskyi:** Narrowed aliases to `["Pavlo Skoropadskyi", "Hetman Skoropadskyi"]` (dropping bare `"Skoropadskyi"`) so `lint_canon.py` never false-fires against son Danylo (`b. 1904`).
- **M4. Meta-editorial leakage in `A7 #6` (`L1991`):** Removed `"while their autumn answers and Moscow's price belong to the coda"` and kept `§37` strictly in-universe on 1 August (`"...with their autumn answers still ungiven on the day."`).
- **M5. 1915 frontier geography (`"Salorno–Brenner line"`):** Corrected to **`"the Salorno line"`** (covering South Tyrol, Bozen, and the critical Franzensfeste Puster Valley rail junction ~85 km south of Brenner).
- **M6. 1919 vs. 1921 Black Sea conflation (`A7 #4`):** Reworded to `"leaving Crimea and the Don–Kuban coast to federal Russia at Harbin"`.

## Should-fix (S1–S6) & Nice-to-have (N1–N4)

- **S1.** Aligned Kashevarov's Moscow Coda timing to **September / autumn 1932** (`"Months"` after May 1932, following his July yen gold-cover work at Thalassia, `L1905`).
- **S2.** Added `"born_approx": true` to `CT-CLARA-KOVAR` and `CT-LORENZO-CAVALLI` in `## Fact changes`.
- **S3.** Added `(?<!hist\. )(?<!historically )` immediately before `(?:dies|died)` in Karl I & Wrangel `add_forbidden` patterns as well.
- **S4.** Aligned `APPROVED` / `PROPOSED` spans in `A7` consistently with `D-1`–`D-15`, and added an explicit `label_note` for `C-1919-TRIESTE-TRANSIT`.
- **S5.** Reworded Clara Kovář in `A7 #3` to `"outside the inner seal until the 1927 newsreels reveal what she shipped."`
- **S6.** Tightened Krivoshein → Tereshchenko transition in `A7 #4` (`"...dies naturally in Moscow in 1921–1922, and by the late 1920s the premiership passes to..."`).
- **N1–N4.** Replaced `"an ~845-kilometre"` with `"a roughly 845-kilometre"`; split `A7 #1`'s closing sentence; tightened Abbeville to `"congested, bombed and shelled"`; anchored Bethlen to `"through the 1920s"`; noted `UA`/`RO` on `C-1919-HAGUE` and `CH`'s observer obligation on `C-1915-PARECCHIO-ACCORD`; named `"Chancellor Heinrich Brüning"` in `A7 #6` (`L1991`).


---

# Fresh-Context Adversarial Review of `CR-095.md` (Revision 7)

Reviewed `book-agent/revision/CR-095.md` (Revision 7, commit `b669332`) against `master_storyline.md`, `commitments/data/ledger.toml`, `commitments/ledger.py`, `preflight.py`, `cr_facts.py`, `lint_canon.py`, `canon_facts.toml`, `character_registry.json`, `character_bible.md`, `AGENTS.md`, `CR-040.md`, `CR-041.md`, `CR-043.md`, `CR-086.md`, `CR-091.md`, and `CR-094.md`.

**Verdict:** Near-ready (requires a quick Revision 8 before integration). All 46 `LNNNN` citations, all `ledger.toml` quote constraints, all 13 existing + 18 new registry IDs, Option A's coda boundary, the `§30`/`§32`/`§33`/`§34`/`§37` chronological split, and the double-blind Moscow Coda passed clean. Three Must-fix (`M1`–`M3`), six Should-fix (`S1`–`S6`), and four Nice-to-have (`N1`–`N4`) items remain:

## Must-fix (M1–M3)

- **M1. Flat Austrian non-belligerency vs. `master_storyline.md` `L1999` (`PROPOSED — CR-086`):** `L1997` defines Article II's peacetime test strictly bilaterally (*"peace between the Concord and that signatory"*), and `L1999` states *"It would not have covered Vienna, an enemy under armistice, nor the food offered for an armistice in the autumn of 1918."* Under bilateral non-belligerency, Vienna was not Pacifica's enemy under armistice. **Fix:** Add a surgical `A7` amendment to `L1999` (`PROPOSED — CR-086`) harmonizing the sentence with non-belligerency (e.g., contrasting `"Berlin, an enemy under armistice"` while noting non-belligerent Vienna and Bohemia would have stood beside Belgium under Article II in 1919).
- **M2. Tereshchenko age/decade slip (`Canon tensions #7`, L298):** *"opening the premiership by the late 1920s to forty-six-year-old Mikhail Tereshchenko"* conflates his late-1920s appointment (age 41–43) with his 1932 age (46). **Fix:** Change to *"opening the premiership by the late 1920s to Mikhail Tereshchenko (forty-six by 1932)."*
- **M3. Label self-contradiction (`## Decisions` vs. `PROPOSED by the drafter` L355 and `A7`):** Four Rev 6–7 additions (Cavalli/Masaryk May 1931 bridge, Kovář's post-1927 Jáchymov conflict, Julian's private Joachimsthal motive before Shinkolobwe, and Russia's spring 1932 declination / double-blind Moscow staging—plus `D-14`'s Skoropadskyi survival) are stamped `APPROVED` in `## Decisions` while listed under `PROPOSED by the drafter` and tagged `PROPOSED` in `A7`. **Fix:** Reconcile cleanly across `## Decisions`, L355, and `A7`.

## Should-fix (S1–S6) & Nice-to-have (N1–N4)

- **S1.** Add `C-1919-JOACHIMSTHAL-CONCESSION` (and `C-1909-JOACHIMSTHAL-CONTRACT`) to `### Amended commitments`; drop orphan party `NO` (or defer to a Norway/Coda CR).
- **S2.** Fix the 1927 vs. 1930–31 telescope in `A7 #5` (`L1760`) (*"...and sharper still after 1930 as Berlin's pile runs short..."*).
- **S3.** Reframe London's April 1915 vulnerability (`A1 #1`, `A7 #1`) from £50M alone to *multi-year wartime credit and grain advances* (`L1431`, `L1433`) for a fourth major belligerent.
- **S4.** Clarify Tereshchenko (`A8 #1`) as a **conduit / co-signatory** inside Guchkov's British-funded 1916–17 palace-coup circle (fitting his vast personal wealth).
- **S5.** Keep `"trade-bill and warehouse-warrant bridge"` and `"carries Prague's consent"` (constitutional government/Diet) in `A7 #6` (`L1814`).
- **S6.** Bridge `"Jáchymov (Joachimsthal)"` on first storyline appearance in `A7 #3` (`L1459`).
- **N1–N4.** Fix double possessive in `A7 #7` (`"the fuel of Germany's small Berlin–Dahlem pile"`); add the Nov 1918 United Baltic Duchy (Duke Adolf Friedrich of Mecklenburg) to `A4 #1`/`Sources`; note *SMS Kaiserin Elisabeth* for `historical_background.md`; add a `label_note` on `C-1915-PARECCHIO-ACCORD`.
