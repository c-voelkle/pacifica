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
