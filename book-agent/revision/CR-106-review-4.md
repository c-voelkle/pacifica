# Fresh-Context Review — `CR-106.md` (Revision 5)

- Reviewed: `book-agent/revision/CR-106.md`, branch `draft/cr-106`, commit `7242eca6dced3fe9ce8126ca952a0456db959ef7`; canon `book-agent/revision/master_storyline.md` (identical to `main`).
- Independence: fresh context; earlier reviews (`CR-106-review.md`, `-2`, `-3`) not read; no commit history read beyond `git rev-parse HEAD`.
- Author disposition: pending

## Verdict

**Ready after fixes.** 0 blockers, 6 should-fix, 12 minor.

The mechanics are clean and the sequence holds together: the three prongs, the Irish weight, the cipher-room boundary and Iaukea fit canon on dates, ages and offices, and no protected intent is touched. The fixes needed are local. Three are about who acts and with what power: the Reserve Bank is given political acts, the room's limit is written as a rule on one line and as a matter of reach on another, and the insert on `L1751` breaks the antecedent of "That vote". One is date arithmetic on `L1709`, one is two unlisted label changes, and one is a cause-and-effect gap around the May intercepts.

## Mechanical checks

- `python3 book-agent/revision/preflight.py --draft book-agent/revision/CR-106.md`: **0 errors, 0 warnings**, exit 0.
- All 22 `Replace:` blocks under `## B` occur **exactly once** in `master_storyline.md` (L1489, L1709, L1721, L1723, L1742, L1751, L1753, L1756, L1758, L1761 ×2, L1763, L1768, L1771, L1814, L1888, L2069, L2190, L2200, L2202, L2208, L2212). Applied in sequence to a scratch copy (`/tmp/ms_applied.md`), each anchor was still unique when its turn came.
- On a scratch copy of the repo with the integrated storyline: `lint_canon.py` gave **clean (4 files)**, `commitments/ledger.py check` gave **396 commitments, 0 problems** (every existing ledger quote survives, including `"In 1928 she wins two-thirds Senate consent and an Act of Indemnity."` and `"Julian appoints the three common ministers with Japan's prime minister countersigning."`), and `sync_master_storyline.py --check` passed.
- Label boundaries: after each insertion the following text keeps its label at L1489, L1723, L1751, L1756 (both the CR-046 resumption and the Steveni appositive), L1758, L1761 (Chichibu parenthesis and Victoria), L1763, L1768 (`[APPROVED — CR-058]` correctly restored before "In the same year"), L1771 (`[APPROVED — CR-053]` resumes), L1814 (`[APPROVED — CR-045]` restored), L1888 and L2069. **It does not at L1709 or L1742** (see S5).
- The CR's IDs: every `CT-*` the CR cites is in `character_registry.json`.

## Blockers

None.

## Should fix

**S1. The Reserve Bank is given political acts its canon rule does not allow** (`L1771`, the new Irish paragraph after `L1758`, `A2` Jul–Aug row, `A5.3`, `F`).
- `L1771` new: *"in return, Pacifica's Reserve Bank renews the Bank of England's gold credit on ordinary terms, publishes nothing from the Petrograd file, respects British political residency in the Gulf and gives London the one assurance it asks about Ireland"*. Grammatically the Bank gives the Gulf and Ulster assurances and keeps the Petrograd silence. Those belong to Thalassia (Julian's government, and Kashevarov acting under Julian's approval, `L1814`).
- Irish paragraph: *"San Francisco banks and the Reserve Bank agree a standing commercial credit line with Dublin"*. Canon's Reserve Bank watches its cover and lends on rule. `L1705`: *"watches its cover and its own notes and deposits"*. `L1860` (CR-095): *"San Francisco refuses Cavalli's cabled request for Reserve Bank liquidity for Vienna"*. `L1995`: *"The Reserve Bank discounts for them only on its usual rule, at a penalty rate and on good security"*. A standing line from the central bank to a foreign government, extended for leverage, runs against all three. `CR-058` IR-5 says only *"A standing Pacifican credit line, agreed in 1927 on ordinary commercial terms"*. It names no Reserve Bank. The CR is also inconsistent with itself: `A2` has *"Thalassia concludes a standing commercial credit line"* and `B` has *"San Francisco banks and the Reserve Bank agree"*.
- Fix. On `L1771`: *"…it lets Baldwin's cabinet avoid a public capitulation. In return the Reserve Bank renews the Bank of England's gold credit on ordinary terms, and Thalassia publishes nothing from the Petrograd file, respects British political residency in the Gulf and gives London the one assurance it asks about Ireland, that Pacifica takes no position on Ulster."* In the Irish paragraph: *"In the summer of 1927 San Francisco banks, with Thalassia's knowledge, agree a standing commercial credit line with Dublin on ordinary terms…"* Align `A2`, `A5.3`, `D-4` and the `C-1927-IE-CREDIT-LINE` parties. A central bank lending to a central bank (the Bank of England credit on `L1709`) is ordinary and can stay.

**S2. `L1709`: the date arithmetic and two forward references.**
- New: *"Written for two years from April 1925, the facility falls due in May 1927—the very month of the Moorgate raid…"*. Two years from April 1925 is April 1927. The May date comes from the Gold Standard Act's window (Royal Assent 13 May 1925, so it closes 13 May 1927, as `A3` says), not from April.
- The sentence also names *"the Moorgate raid"* and *"the autumn settlement"* with the definite article. The reader meets both only later (`L1756`, `L1771`).
- Fix: *"Written for two years in the spring of 1925, the facility falls due in May 1927, weeks before Britain's gold-dollar instalment of 15 June, and the Reserve Bank declines to renew it automatically: it holds London to a rolling ninety-day standby until the confrontation is settled that autumn."* Update the `C-1925-UK-STERLING-CREDIT` quote anchor (`C`, `F`) and the `A2` 28 April row to match.

**S3. `L1751`: the insert breaks the antecedent of "That vote".**
- Integrated, the text reads: *"In 1928 she wins two-thirds Senate consent and an Act of Indemnity. She has let Iaukea, her old court diplomat, take the common Foreign ministry all the same, so that her own man holds it, and the Act covers his acts with the other common ministers'. That vote is the Realm's rule…"*. "That vote" now follows a sentence about Iaukea's consent. The insert's own close (*"with the other common ministers'"*) is a hard possessive to read, and *"has let … all the same"* after a 1928 sentence muddles the tense.
- Fix: move the insert to after CR-084's T-S1 sentence. The anchor *"a money act, such as cancelling a claim of the Treasury, a majority in both chambers."* occurs once in canon, and the next text starts with the `[APPROVED — CR-101]` label, so no boundary moves. Suggested wording: *"**[APPROVED — CR-106]** The Act also covers Iaukea, her old court diplomat, whom she told in 1927 to take the common Foreign ministry so that her own man would hold it."*

**S4. `L1489`: a limit of reach written as a rule; this disagrees with `L1814` and `A4`.**
- New: *"Against Britain it draws an equally strict line: … but it never breaks Whitehall's domestic Cabinet papers or its secret service's personal couriers."* "Equally strict line" puts the limit beside the partner rule, which is a choice the room makes. `A4` and the new `L1814` sentence treat it as a matter of reach: *"London's secret-service couriers to Harbin never pass over the overseas diplomatic and naval circuits Pacifica's cipher room reads"*. Couriers are not "broken", and Cabinet papers do not travel by wire.
- Fix: *"**[APPROVED — CR-106]** Against Britain its reach has hard edges: it reads British official traffic in China and the Pacific from 1925 and, by 1927, the overseas diplomatic and naval circuits to the Turkish Straits and the Black Sea, but Whitehall's Cabinet papers and the secret service's couriers never pass over any wire it can reach."* Optionally add how the Black Sea traffic is taken; on page the room has no visible means of reaching circuits east of Malta.

**S5. Two label changes are not listed** (`L1709`, `L1742`).
- `L1709`: in canon, `**[MODEL — CR-057]**` stands after "monetary gold", so by the house rule *"The deflation that follows in Britain is partly San Francisco's interest…"* is MODEL. The replacement resumes with `**[APPROVED — CR-057]**`, which changes its status. `C` concedes the MODEL span (*"rather than L1709's mid-sentence MODEL span"*) but does not list the change.
- `L1742`: *"The western squadron is reserved … Takahashi remains in Tokyo. Japan keeps crown, Diet…"* sits under `**[APPROVED — CR-057]**` in canon. The replacement resumes with `**[APPROVED — CR-021]**`.
- Fix: resume with the labels canon has (`[MODEL — CR-057]`, `[APPROVED — CR-057]`). Or list both as label-scope corrections under `## C` (or as a tension) for the author to decide. Do not make the change silently.

**S6. The May intercepts have no visible effect on page, and the cause on `L1763` names nothing London could see** (`L1756`, `L1763`, `A4`).
- New `L1756`: *"…and Julian reads them as a cabinet that has seen its chance in Japan's panic and means to take Baku while Tokyo is down."* The next sentences (Moorgate, the sheet) never tie back to that reading. A reader sees no decision follow from it, which breaks the author's rule that every move has a visible cause and effect. "While Tokyo is down" also leaves the logic implicit: Baku matters because Thalassia's money and attention are tied up in Tokyo.
- `A4` claims the reading is *"enough to time the sterling standby"*. The standby's timing is fixed by the facility's maturity (S2), so the room can shape its terms but not its date.
- New `L1763`: *"the Foreign Office cannot explain how surely Thalassia moved in the spring"*. On page, Thalassia's only spring moves are a renewal refusal that falls on a known calendar date and a sheet shown in June. Neither tells London that its cables were read.
- Fix, `L1756`: *"…means to take Baku while Thalassia's money is tied up in Tokyo, and he gives Kashevarov leave to show a sheet."* This agrees with `L1814` (*"Julian approved showing a sheet and was not told what it would cost"*). Fix, `L1763`: *"Going over the year, the Foreign Office cannot see how Thalassia knew to answer the Baku review in the very weeks the Admiralty's Batum orders went out, and from then London assumes that its Pacific cables are read."* In `A4`, change "time the sterling standby" to "set the terms of the May renewal".

## Minor

**M1. `A2` (mid-October row) and `A6` say "same day" for the seal opening.** Canon `L1761` has *"In the days of the demonstration Julian and Martin Lee open the seal"*. The seal is in the Thalassia archive on Kāneʻohe Bay (`L1437`), and the shot is in the gyre "far enough from Hawaiʻi", so Julian cannot do both on one day. Write "in the days of the demonstration, on Julian's return" in `A2`, `A6` and the `CT-MARTIN-LEE` note. The `B` text is already right.

**M2. A claim about CR-084 is inaccurate.** In `Depends on` the CR says *"T-B5c itself was left OPEN by the author on 24 November 2026"*, and `A4`, `D-2` and `C` say "stays as the author left it". `CR-084.md` R-21 (approved 24 November, 20:30) reads *"After integration: the cipher room does not read the dominions' traffic at Fanning (T-B5c)"*, which is what `L1959` embodies. The CR states nothing about Fanning, so nothing breaks, but the wording should be "decided by `CR-084` R-21 and embodied in `L1959`". That is also the real reason the AGENTS.md line-160 OPEN note can be cleared.

**M3. Baba Gurgur's date** (`L1771`, `A2`, `A7`, `Sources`). Wikipedia gives *"3 a.m. on 15 October 1927"*. GeoExPro and other industry histories give 14 October. Add a note like the CR's Dáil note, or write "in mid-October" on page.

**M4. Irish history, in the paragraph after `L1758`.** (a) De Valera's American fundraising for a paper began with his spring 1927 US tour, before Fianna Fáil entered the Dáil. *"When … enter the Dáil on 11 August 1927, Edward Doheny … openly carry his private fundraising"* makes the Dáil entry its trigger; write "From 1927". (b) Newsreel cameras did not film inside the chamber. Write *"show de Valera arriving at Leinster House to take his seat"*.

**M5. `L1768`: the insert says the same thing twice and garbles a phrase.** The canon sentence just before already says *"Ottawa keeps the contract"*, and `L1765` already has Whitehall barring Cornish pitchblende. *"slams Cornwall's pitchblende doors shut"* is an idiom out of register, and *"a commercial Canadian-chartered contract"* garbles the ledger's *"a Canadian-chartered company"*. Suggested: *"London makes that request in the weeks after the October demonstration; Mackenzie King's government answers that it will not break a Canadian company's contract."*

**M6. The closure notes in the open-items list** (`L2190`, `L2202`, `L2208`, `L2212`). They use an italic parenthesis with the semicolon inside (`*(… is settled by CR-106;)*`). Existing items use plain `(… is settled by CR-086)` with the semicolon outside, e.g. on `L2190` itself. Match that style.

**M7. `B` "Labels:" line.** It says the label marks sentences under *"D-1–D-14"*. The `L1751` and `L1763` inserts come from `D-15`, so write `D-1`–`D-15`.

**M8. Canon tension #2 misreads its source.** "Kaiulani's newsreels" in `CR-058.md` line 167 is most likely Victoria's old stable ID (`CT-KAIULANI`; AGENTS.md: *"earlier Kaiulani means Victoria"*), not the Princess. Under Victoria's 1913 rule the Office's films go out through the press estate (`L1780`), so the harmonization stands. Reword the reason.

**M9. "her seal"** (`L1761` Victoria insert, `D-7`, set piece 5). Canon makes the seal Julian's sanction and the twenty-year term Victoria's condition (`L1761` *"a year inside Victoria's term"*). Suggested: *"that he has broken her term a year early only to set another, and that she will not live to see it end."*

**M10. A. F. Kashevarov** (`A4`, `D-11`, `Sources`). The dates 1809–1870, his Kodiak Creole origin and the general's rank are consistent with standard references. I could not confirm a retirement in *December 1865* from an accessible source, and "Alaska Anthropological Association records" is not a citable source. Cite the Russian biographical entry, or write "retired a major-general in the mid-1860s".

**M11. `L1742` wording.** *"whom Tokyo has known since 1884 and Honolulu since Victoria's Hawaiian court"* reads oddly for a Hawaiian aliʻi born at Waimea. Suggested: *"whom Tokyo has known since 1884 and who has served Victoria's court for forty years"*.

**M12. The Hargrave promotion (`L1753`) no longer serves anything on page.** After R7 Hargrave appears only in `A8` and `C`. The promotion is author-approved (`D-14`) and harmless; the note is so the author knows it is now unrelated to the 1927 text.

## Literary check

- **No banned patterns.** The new on-page sentences have no "not X, but Y" or "is not X, only Y" epigrams and no aphoristic closers. Victoria's *"opened her seal only to set another"* is a reproach in reported speech, not a maxim (see M9 on the noun). Her lines give her a motive and a cost: public silence because the attachés are watching, private anger, and the quarrel kept out of the consent fight.
- **Agency is mostly clear.** Julian reads the intercepts, Kashevarov chooses the sheet, Iaukea asks Victoria, and Victoria answers. The exceptions are the Reserve Bank acting as a foreign ministry (S1) and the intercepts that lead to nothing on page (S6).
- **The Irish paragraph is a catalogue.** Four events across three years, two of them pluperfect recaps, framed by *"in Pacifica's style of money, recognition, infrastructure and open reporting"*. The author prefers one plausible counterfactual that moves the plot. The CR already has one in IR-3: a sixty-cycle Shannon set in Britain's newly standardized fifty-cycle islands. Leading with that, and naming London's reading of it, would make the weight felt before `L1771` cashes it. Optional.
- **Baba Gurgur on `L1771` is decoration.** The gusher is dated but does nothing: the text does not say why it would make London readier to admit an enlarged American–Pacifican group. Either give it an effect (for example, it makes the American group's entry urgent in Washington and costly to keep refusing) or drop it from the canon sentence and keep it in `A7`.
- **`L1723`.** *"That month moves the sea demonstration from September to October 1927"* is serviceable but flat. A month's slip matters if it lands the shot after the June settlement and in the week Kirkuk comes in, which the CR's own calendar already shows.
- **Readability.** The `L1742` insert carries five facts in one sentence. It reads, but would sit better split after "1884".

## Holds up

- **Ages and dates.** Iaukea is 71 in spring 1927 and 75 in autumn 1931 (born 13 December 1855). Victoria is 88 in mid-October 1927 (born 1 November 1838, `canon_facts.toml`). Hoare is Air Secretary in 1924–29 and Churchill was War Secretary in 1920. The 15 June instalment agrees with the ledger's December instalments (`"the instalment of 15 December 1938"`).
- **Authority.** The Iaukea age-rule tension is sound: `L1070` extends sixty-eight to *"every senator, judge, Commissioner, estate head and senior officer"*, not to a Concord treaty ministry. Chichibu at sea respects `L1816`/`L1818` and AGENTS.md: he is a representative with no command. Julian's appointment with the prime minister's countersignature agrees with `L1742`.
- **CR-045 and CR-046.** The boundary preserves `CR-045`'s ambiguity: Kashevarov's warning is still "later than it could have" been. Mikhailov's death, Zhang's murder and the "one sheet only" rule are untouched. The P8/P11 wording matches `CR-046.md`, including Steveni as Knox's liaison at Omsk.
- **CR-058.** IR-2 to IR-5 are carried faithfully apart from S1, with no arms and no position on partition. Ulster becomes London's one ask on `L1771`, which gives the Irish weight a visible effect.
- **`L2015` and `L2043`.** London's 1927 assumption now has a stated origin (strengthen it per S6), and the room still reads British traffic in 1932, as `L2043` requires.
- **Protected intents.** None touched.
- **Historical checks verified:**
  - Gold Standard Act 1925 s. 2(1). The text matches the CR's paraphrase, including the two-year redemption proviso ([World Gold Council PDF](https://www.gold.org/sites/default/files/documents/1925apr28b.pdf)).
  - Royal Assent on 13 May 1925 ([Hansard](https://api.parliament.uk/historic-hansard/commons/1925/may/13/royal-assent)).
  - The Arcos raid on 12 May 1927, authorised by Joynson-Hicks *"with their knowledge and assent"* of the Prime Minister and Foreign Secretary ([Hansard, 16 May 1927](https://api.parliament.uk/historic-hansard/commons/1927/may/16/arcos-limited-police-search)).
  - Siemens' Shannon contract of August 1925 ([History Ireland](https://historyireland.com/?p=36480)).
  - The Dáil entry on 11–12 August 1927; the CR already notes the date spread ([RTÉ](https://www.rte.ie/archives/2022/0720/1311327-fianna-fail-enter-dail-eireann)).
  - Baba Gurgur on 15 October per [Wikipedia](https://en.wikipedia.org/wiki/Baba_Gurgur), 14 October per [GeoExPro](https://geoexpro.com/the-first-oil-discoveries-in-the-middle-east/) (M3).
  - From the reviewer's own knowledge, also correct: Takahashi's moratorium of 22 April 1927, the Red Line of 31 July 1928, Britain off gold on 21 September 1931, and the Balfour Declaration of November 1926.
