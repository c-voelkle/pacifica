# CR-093 — fresh-context canon check

**Reviewed:** `book-agent/revision/CR-093.md` (DRAFT, revision 1), as the integrator will receive it, on branch `draft/cr-093`, 30 November 2026. Fresh context: no outline, outline review, outline canon checks, session notes or branch history read. Canon read: `master_storyline.md` (every cited line and its neighbours), `canon_facts.toml`, `character_registry.json`, `character_bible.md`, `commitments/data/ledger.toml` and `commitments/ledger.py`, `CR-074.md`, `CR-086.md`, `CR-088.md`, `CR-085.md`, `CR-090.md`, `CR-091.md`, `CR-092.md`, `AGENTS.md`.

**Tools run (read-only):**
- `preflight.py --draft`: exit 0, 0 errors, 18 warnings (the eighteen new IDs must land in the registry in the same commit; expected).
- `cr_facts.py preview` (and `--tensions`): canon lint clean, 4 files. On CR-093.md itself, 36 unknown-ID findings (expected until the registry lands) and 1 "departure from canon": the new `Crown Prince Yi Un` pattern matching its own definition in the JSON block (line 360). It is not a real departure.
- All 41 storyline anchors cited as `Lnnnn ("…")` were checked against their lines. Every phrase is at the cited line.
- **Integration simulation** (in a scratch copy, outside the repo): every `A7` passage applied to `master_storyline.md` as instructed. `lint_canon.py`: clean. `ledger.py check`: **6 failures** (see M1).

## Verdict

**Ready after fixes.** The storyline text fits its anchors. Dates, people and places agree with canon. The protected intents are respected: nothing touches Noe Ward's death or 1888, Julian is never President, there is no throne abeyance and there is no extermination. The four §37 amendments carry Tension 1 Case B cleanly through CR-086's signing order and `L1961`.

Two things block integration, both in the ledger plan of `E`:
1. The `L1895` amendment silently breaks two ledger quotes that the CR does not list. Two other quotes (`C-1878`, `C-1887`) need replacing but this is only implied.
2. About a dozen new or amended commitments have no storyline sentence they could quote. `ledger.py check` requires a quote for each, and the ledger's rules forbid recording what the storyline does not state.

Beyond that, the fixes are:
- arithmetic and wording inside the `MODEL` layer (the land tax after 1923, the "one revenue" of customs);
- label hygiene in the amended §16 and §37 lines;
- one knowledge question (Yi Kang never learning of Unsan after the public roll reading of 1922);
- a character-documentation gap: the dossiers and existing-person notes are left in the outline.

---

## MUST-FIX

**M1. The `L1895` amendment breaks two ledger quotes that `E` does not list, and two more quotes need explicit replacement.**
- **CR-093:** `A7` §37, lines 200–202 (`replace "Japan and China attend from the standing alliance."`); `E`, lines 274–275 and 284.
- **Canon:** `ledger.toml` lines 3927 (`C-1922-STANDING-ALLIANCE` more_quotes: "Japan and China attend from the standing alliance.") and 4306 (`C-1932-THALASSIA` more_quotes: "Germany, Britain and France enter the monetary settlement; Japan and China attend from the standing alliance."). Also line 1569 (`C-1878-KR-TREATY` quote "…around 1878–1880 through Li Hongzhang's mediation") and line 1845 (`C-1887-KR-GUARANTEE` quote "British withdrawal rests on a proposed…").
- **What is wrong:** After integration the sentence ends "alliance, **[APPROVED — CR-093]** and Korea attends…", so neither quote matches (`ledger.py` normalises only whitespace and curly quotes). The simulation confirms six failures: these four, plus `C-1932-ARTICLE-I` and `-II`, which `E` does foresee. For `C-1878` and `C-1887`, `E` amends the terms but never says to replace the quote. `C-1878` also needs `from = 1879` and `status = "APPROVED"`, `cr = "CR-093"`, because the new `L770` is labelled APPROVED and the checker compares labels.
- **Fix:** In `E → Amended commitments`, add:
  - `C-1922-STANDING-ALLIANCE`: replace the more_quote with "Japan and China attend from the standing alliance".
  - `C-1932-THALASSIA`: shorten the more_quote to "Germany, Britain and France enter the monetary settlement; Japan and China attend from the standing alliance", and update its `conditions` text to include Korea.
  - `C-1878-KR-TREATY`: new quote "Korea signs its first Western treaty with Pacifica at Chemulpo in 1879", `from = 1879`, `status = "APPROVED"`, `cr = "CR-093"`.
  - `C-1887-KR-GUARANTEE`: new quote "British withdrawal rests on a China–Russia–Pacifica guarantee of Korean territory, concluded by exchange of notes in February 1887".

  Then state in `B` that `ledger.py check` was run against the simulated storyline.

**M2. Commitments in `E` that no storyline sentence states, so they cannot be quoted.**
- **CR-093:** `E`, lines 279–304. Specifically:
  - `C-1899-KR-GYEONGIN-CREDIT`;
  - `C-1905-KR-GYEONGUI-BONDS` (the storyline has "Korean ownership of the Gyeongui line", line 162, but no bonds and no customs security);
  - `C-1924-ENKAISHU-PROTOCOL`;
  - `C-1925-SINO-KOREAN-MANCHURIA`;
  - `C-1926-KR-NORTHERN-HYDRO-BONDS` (line 186 says only "a Korean-majority company builds the north's first hydro");
  - `C-1898-KR-HANSUNG-FRANCHISE` (the 1898 franchise, its 25 years and "enforced at expiry" are not stated);
  - `C-1924-KR-TARIFF-AUTONOMY` (only "in 1929 Korea takes back its tariff");
  - `C-1897-WARNINGS` gaining `KR` (`A-6` says "Korea joins the warnings compact of 1897", line 53, but no `A7` passage does);
  - the notes on `C-1906-MANILA-SHANGHAI-CABLE` (Incheon–Chefoo) and `C-1927-KAMCHATKA-CO` (15,000–25,000 workers);
  - `C-1887`'s "Russia's guarantee lapses".

  Unresolved item 44 (line 222) also lists "the terms of Korea's Gyeongin credit", which the storyline never mentions.
- **Canon:** `ledger.toml` header lines 5–13 ("Record only what the storyline states… Never fill a gap"); `ledger.py` lines 124–126 and 159–165 (a missing `quote` or an unfound quote is an error).
- **Fix:** Either add short `A7` sentences, or move these entries to a later CR and drop them from `E` and item 44. Possible sentences:
  - §25, after the 1899 paragraph: "The Gyeongin line opens in 1899 as a Korean-Pacifican company on San Francisco credit."
  - §26 Treaty of Seoul: "…Korean ownership of the Gyeongui line, bought with bonds on the customs…"
  - §33 1920s paragraph: the 1924 Enkaishū school and consular protocol, the 1925 Sino-Korean convention on Manchuria, tariff autonomy "in stages from 1924", and the hydro company's bonds placed in Tokyo and San Francisco.
  - §25 Unsan/warnings: "Korea joins the warnings compact in 1897."

  For `C-1887`, either cite `L1238 ("renunciation of claims in Korea")` as a more_quote with `ended = 1905`, or keep the lapse in `open`. Put the Kamchatka figure in `open` only if the storyline states it, which it should not, since it is MODEL.

---

## SHOULD-FIX

**S1. The land-tax arithmetic after 1923 does not close.**
- **CR-093:** `P-13`, line 108: "raises the land-tax rate by about a third… Without the amendment the 1932 land tax would be ~12.5–13.5 million won rather than ~14–16 million". The `MODEL` table, line 67, gives ~12.0 (1920) and ~14–16 (1932). `A-12`, line 58.
- **What is wrong:** A rate rise of about a third on a base of 12.5–13.5 gives ~16.7–18, not ~14–16. The historical analogue in the CR's own Sources (line 473: 13/1000 → 17/1000, about +31%; 11.6 → 15.3 million yen) works only if the base stays flat at ~12.
- **Fix:** Make the counterfactual "~11.5–12 million won (assessments fixed since the survey)". Then ×1.31 gives ~15–16, which fits the table's ~14–16 and the colonial ~15. Alternatively, keep 12.5–13.5 and raise the 1932 figure to ~16–18.

**S2. "One leg, customs" contradicts the `MODEL` table.**
- **CR-093:** `A1`, line 47 ("Korea's fiscal base stands on one leg, *Haegwan* customs"); `A7` §27, line 166 ("Korea's lean years run from 1905 to 1916 on one revenue, its customs").
- **What is wrong:** The table (lines 66–67) has the land tax larger than customs in every column before 1932: 1905 ~5.5 against ~1.8; 1911 ~6.5 against ~3.2.
- **Fix:** Say what is meant: "on one revenue it can pledge, its customs", or "one revenue that rises, its customs; the land tax sits on the old rolls".

**S3. The §33 paragraph has the land tax paying for Seoul's buyback, which elsewhere is on municipal bonds, and omits what the 1923 rise was for.**
- **CR-093:** `A7` §33, line 186 ("In Korea the land tax pays for Hangul schools, levees and the buyback of Seoul's power in 1925–1927").
- **What is wrong:** `A-7` (line 54) and `C-1898-KR-HANSUNG-FRANCHISE` (line 291) have the buyback "on municipal bonds". `P-13` gives the railway bonds as the reason for the rise. The sentence also repeats "In Korea" from the one before.
- **Fix:** "…because the railway bonds rest on it. The land tax also pays for Hangul schools and levees; Seoul buys back its power and trams on municipal bonds in 1925–1927…"

**S4. Yi Kang "never learns" of Unsan, though canon makes the Unsan year an open secret and reads it out in public in 1922.**
- **CR-093:** `P-11`, line 102 ("**Yi Kang never learns that Julian was at Unsan.**"); `A6`, line 120.
- **Canon:** `master_storyline.md` L1236 ("After his accession it becomes an open secret among the companies, *the prince's year*") and L1555 (Madsen reads "'Private David Kahale, Unsan, 1904.'" at Sacramento, and "Tate's men and the veterans who know hear that the Sovereign has been read out").
- **What is wrong:** Korea hosts the Unsan venture guard, staffed by company veterans, until 1947. A friend who becomes a strong monarch in 1926 never hearing the companies' open secret needs a reason. The author's words of 21:37 (line 35) make this conditional ("If not, it may as well remain secret from him too"); the CR records it as decided.
- **Fix:** Either give the reason in one clause (Korea's court never reads Sacramento's roll, and nobody tells a foreign monarch the companies' gossip), or soften it to "Yi Kang never speaks of it to Julian; whether he knows stays OPEN". Note which the author chose.

**S5. Label scope in the amended lines.**
- **CR-093:** `A7` §16, lines 138–140; §37 `L1941`, lines 204–206; §37 `L1953`, lines 208–210.
- **Canon:** L810 opens under **[APPROVED — CR-029]**. L1941's "China, Caledonia, Mexico…" sits under **[PROPOSED — CR-086]**. L1953 sits under **[PROPOSED — CR-086]**.
- **What is wrong:**
  - At L810 the inserted **[APPROVED — CR-093]** sentence leaves "The decision gives Pacifica a duty… Foreign commitments pause…" under CR-093's label instead of CR-029's.
  - At L1941 and L1953 Korea's signature and the Formosan and Korean contracts, approved in `D-4`, are inserted without a label, so they read as CR-086's PROPOSED.
- **Fix:**
  - L810: restore "**[APPROVED — CR-029]**" after the new sentence.
  - L1941: "…the Gulf Republic and the Confederacy have no programme, **[APPROVED — CR-093]** and nor has Korea; they sign…" (or an equivalent with its own label). Then update `C-1932-ARTICLE-I`'s more_quote to match.
  - L1953: "**[APPROVED — CR-093]** Japan's contracts for Formosa's and Korea's crops, **[PROPOSED — CR-086]** Chile's nitrate contracts…".

**S6. `A7` labels do not match the CR's own PROPOSED and MODEL lists.**
- **CR-093:** line 132 says drafter's details are labelled PROPOSED, but no `A7` passage carries a PROPOSED label. Line 384 lists "a Hangul paper" and "a panel of the four capitals" as drafter's PROPOSED details, yet these also appear in the APPROVED `P-9` (line 97) and `P-15` (line 110). New drafter details sit under APPROVED, for example "Victoria credits her son's eye" (line 160) and "Within days" (line 148).
- **MODEL figures under APPROVED:**
  - "about thirty million yen in bonds" (line 178);
  - "storm warnings halve the drownings" (line 186);
  - the land tax "by a third" (line 186) is the approved rate rise, but its yield is MODEL.
- **Fix:**
  - Decide whether the Hangul paper and the four-capital panel are approved (then drop them from line 384) or proposed (then label them in `A7`).
  - Mark the drafter's new details **[PROPOSED — CR-093]**.
  - Add **[MODEL — CR-093]** after "thirty million yen" and after the halved drownings.
  - The OPEN list (line 386) has "the date… of the first printing of Min's farewell", but `A7` line 162 gives "the next morning". Align them.

**S7. Registering Itō reverses a CR-090 decision without saying so.**
- **CR-093:** `E` registry, line 309; Fact changes, line 352 (`CT-ITO-HIROBUMI`).
- **Canon:** `character_bible.md` line 2498: "Itō Hirobumi, Yamagata Aritomo… stay in the background without IDs" (CR-090 `A6`, D-4).
- **Fix:** In `B` (companion files), list the bible line to amend (remove Itō from the background list, with a pointer to CR-093) and note the amendment of CR-090 D-4 for Itō.

**S8. The character documentation needed for integration is left in the outline.**
- **CR-093:** `E` registry, line 308 ("their Korea roles as in the outline's `D1.4`"); line 309 (eighteen new people, no dossier text).
- **What is wrong:**
  - `validate_character_docs.py` requires a bible dossier heading (`### CT-… — `) and a matching registry profile for every new ID. CR-093 gives none of the eighteen texts.
  - Six of the sixteen "existing people who gain a note" have no Korea role anywhere in the CR body, so their notes would add canon the CR does not show: `CT-YUAN-SHIKAI`, `CT-SAITO-MAKOTO`, `CT-ARAKI-SADAO`, `CT-SAIONJI`, `CT-TAKAHASHI`, `CT-TV-SOONG`.
- **Fix:** Add to `E` a short dossier per new person (born/died, role, labels) and a one-line note per existing person. Drop any existing-person note whose role is not stated in `A`.

**S9. The impact notes miss four companion edits.**
- **CR-093:** `B`, lines 242–249.
- **Missing:**
  - `historical_background.md`: AGENTS.md line 29 puts sources and the reasons for divergences there. The `## Sources` section and the divergences (Eulmi, Itō, Yi Yong-ik, Gojong's reign to 1919) have no destination.
  - `AGENTS.md` line 142: CR-074's OPEN list still says "the company's part in Queen Min's survival in 1895".
  - `change_requests.json` line 5104: the same OPEN-1 text in CR-074's register entry.
  - `character_bible.md` line 2498 (S7).
- **Fix:** Add all four to `B`.

**S10. The 8 October 1895 paragraph is placed before the 1894 stand-down.**
- **CR-093:** `A7` line 146 ("§25 — after `L1090`, a new paragraph").
- **Canon:** L1092 ("Through the war the companies serving China and Korea stand down… the guard at Seoul keeps to the palace") follows L1090.
- **What is wrong:** Inserting after L1090 puts 1895 before the war-time stand-down of 1894.
- **Fix:** Insert after L1092, and change `B` (line 232) to match.

---

## NICE-TO-HAVE

**N1. Chronology of the other insertion points.**
- After L1098, line 150: the Empire and harbour paragraph interrupts the 1898–99 war narrative, which continues at L1100 ("Russia loses Vladivostok…"). Insert after L1100.
- §27 (1908–1913), line 164: the paragraph carries 1905–07 events (Yi Yong-ik's death, Ahn's return) and Itō's death "about 1916".
- §32 (1920–1922), line 176: Gojong's death of January 1919 and the 1918–20 vote; §31 (1918–1920) fits better.
- After L1660 (1927), line 180: the passage opens with April 1926.
- After L1961, line 216: the autumn ratification comes before the August *won* break.

Consider reordering sentences within these passages.

**N2. "Refuses a fourth crown twice" is loose.**
- **CR-093:** `A0`, line 43, against `P-14`, line 109, and `A7`, line 182.
- The 1927 refusal is of entry beside Japan (a third chair); only February 1932 answers the fourth-crown talk.
- **Fix:** "declines Ka Lōkahi in 1927 and a fourth crown in 1932".

**N3. The forbidden patterns are narrow, and one matches itself.**
- **CR-093:** lines 358–361.
- `Queen Min (?:is|was) (?:murdered…)` misses "Queen Min's murder", "the assassination of Queen Min" and the alias "Empress Myeongseong". The Min Yeong-hwan pattern misses "kills himself" and "takes his own life". The Itō pattern does not guard "Resident-General".
- `Crown Prince Yi Un` matches its own definition in the CR (the preview's one "departure"). It would also trip if the Yi Kang dossier repeats the phrase.
- **Fix:** Broaden these patterns, for example `(?:Queen Min|Empress Myeongseong)(?:'s)?[^.]{0,20}(?:murder|assassinat)` and `Itō[^.]{0,40}Resident-General`. Mention the self-match in `B`.

**N4. The Gyeongbu bonds: "gold-backed" against "secured on the land tax".**
- **CR-093:** `A-5`, line 52 ("gold-backed bonds"); `P-13`, line 108 ("secured on the land tax"); `C-1918-KR-RAILWAY-BONDS`, line 297, which has no `secured_on`.
- **Fix:** Call them "gold-clause bonds secured on the land tax" and add `secured_on = ["the land tax"]` to the ledger entry.

**N5. Ledger details.**
- `C-1897-UNSAN` (line 279): add `renewals = [1922]` beside `until = 1947`.
- `C-1932-ARTICLE-II` (line 287): put "Japan's contracts for Formosa's crops" on the `CN` owes line as well as Korea's on `KR`, since Formosa is Chinese.
- `C-1905-KR-STABILIZATION` (line 294): its Tokyo banks are not represented among the parties. Say so in `open`.

**N6. Unresolved item 44** (line 222) omits two of the CR's own OPEN items (line 386): the margin of the 1923 land-tax vote, and the date and paper of the first printing of Min's farewell. Add them, and drop the Gyeongin credit unless M2 adds it to the storyline.

**N7. Header and Sources.**
- The header (line 4) records Part D as approved at 22:01 but not `D-7` (22:53, line 382).
- Sources, line 432, marks Itō's Harbin death and Gojong's death "not rechecked"; line 470 marks the same facts "verified". Keep one.
- `A-8` (line 55) has *Kyŏngbang* founded in 1917–18, against the verified 5 October 1919 (line 440). It is a fair divergence (no colonial Company Law), but mark it as one.

**N8. Watch items near the protected intents.**
- Nothing in `A7` touches 1888, and the CR rightly keeps the autopsy and the rumour off the page.
- Two approved beats sit close and should stay off the page or stay neutral:
  - `P-11`'s "a rumour of poison has nothing to feed on" at Gojong's death (line 102);
  - "Lady Eom never returns to the palace" (line 102), which keeps Queen Min's historical expulsion of a rival consort in force.
- With Queen Min's distrust of "a grown prince who is not her son" and her queen-to-queen letter from Victoria (line 152), a reader could pair the two queens over a non-biological heir.
- **Fix:** In `Canon tensions → Departures adapted` (line 330), add that the poison rumour, Lady Eom and the Queen's motive for keeping Yi Kang abroad stay out of the storyline and out of any Victoria scene.

**N9. "He is not told of Korea's reserve."**
- **CR-093:** `P-16`, line 114.
- A public law with San Francisco granary bonds, in a year when the cabinet counts the world's grain, would reach Julian's cabinet.
- **Fix:** "Nobody points out to him what it rhymes with." The rhyme still belongs to the reader.

**N10. Small historical and naming points** (*Hist.* checks; no other errors seen):
- "Treaty of Chemulpo" (lines 89, 136) shares its name with the historical Japan–Korea and US–Korea treaties of 1882. That is acceptable, but `historical_background.md` should say so.
- Queen Min is styled "Queen" through 1917, after the Empire of 1897 (lines 152 and 170). Consider "the Empress" from 1897, or a note that the Chronicler keeps the familiar style.
- "Matsudaira Yoshiko of the Aizu house" (lines 102 and 190) is not among the verified items (line 434). Add a source for the Aizu line.
- The brown-rice fall of ~56% (line 112) is sourced to a Suncheon city history (line 458). Check that it is a national series and not a local one.
- `P-16` uses the historical 1930 record crop (~19.2 million *koku*) beside a model whose normal 1932 crop is ~16.5–17.5. Give the model's own 1930 figure (MODEL, for example ~18.5–19.5) so that the glut and the table agree.

**N11. Coverage comments.** The amendments at L810, L1895, L1941, L1953 and L1959 carry no `<!-- CR-093 … -->` comment. That is not required, since the ID appears elsewhere, but a comment would help the next integrator find them.

---

## Checked and found consistent (no action)

- **Anchors.** All 41 cited phrases are at their lines.
- **Julian's timeline:**
  - January 1886 birth; Carquinez 1900–03; Unsan from February 1904.
  - Out of Unsan by Pyongyang and Chemulpo in spring 1905; Cho Man-sik is 22 then.
  - The Pyongan report during the Urajio peace (L1236, L1265; character bible lines 136 and 93).
- **The guard in 1888–1905:**
  - Daniel Vance and Madsen in Korea in 1889–94; the 1895 captain is not Daniel, who is at Jambongan.
  - The company ends in 1905 and Korean officers replace it (CR-074 F2, D9; CR-091).
- **The Korea framework of 1894–1905.** Queen Min survives 1894–95 (L1090). The 1894 three-power guarantee and the guarantors at Wanbaoshan (L1823). Russia's renunciation at Urajio (L1238). Korea never a protectorate and never annexed (L1241).
- **Article II and the signing order.** Article II is the Concord's undertaking, with "scheduled contracts to which the Concord or either partner is a party" (CR-086.md line 275). This makes scheduling Japan's Korean contracts coherent with L1849. The signing order puts Korea after China (L1959). Ratification is in the autumn (L1961). L123 needs no change.
- **Rice:** `A-1` and the table balance. 1932: 16.5–17.5 minus 3.0–4.0 exported gives ~0.62–0.67 per head at 20.5–21.0 million. 1920: ~0.69. 1931: ~0.52–0.54 against the stated ~0.55. The reserve's 0.60 line and its 1.5 million *koku* stock are coherent. L1702, L1755, L1809 and L1849 stand.
- **Railways:** ~1,800 km (1920) and ~3,100–3,400 km (1932), about 72–79% of the colonial ~4,280. The ~30 million yen, the 15-year redemption option of 1905 and the 1918–20 redemption agree. `C-1919-HAMGYONG-CONCESSION`'s `term_years = 30` equals `until − from`.
- **Places and dates:** Thalassia stands on Oʻahu and "Victoria holds Thalassia and Honolulu" (L961, L1377), so "Victoria at Honolulu" in 1899 fits. The add_person dates match the historical record or the CR's stated divergences, and `died_month` is a supported field.
- **Integration simulation:** with every `A7` passage applied, `lint_canon.py` is clean (4 files). The ledger failures are those in M1.
