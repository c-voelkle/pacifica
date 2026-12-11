# CR-108 to CR-112 — fresh-context review of the integration (stage 4)

**Reviewer:** fresh context. I had not seen the drafting sessions. I read `AGENTS.md`, the integration plan (§1–§19), the five CR decision tables, `git diff origin/main...HEAD` (storyline, ledger, `canon_facts.toml`, character bible, registry, register, `historical_background.md`, planning, `AGENTS.md`) and checked the ledger and fact records mechanically against `origin/main`. Line numbers are those of `master_storyline.md` on `integration/cr-108-112` (HEAD `8c9cc50`).

## Verdict

The integration works. A reader of §1–§25 alone gets the approved story of the five CRs, including the author's notes of 10–11 December, in chronological order and in the storyline's own voice: Caleb with Sutter's riflemen, Providencia, the font, the convention of 18–31 May, Olompali and the one killing, the exchange of 2 August, the four finders and the deed, the licence by residence, Kohler, Abigail as the private life with Pruett who knows, the charge of spring 1850, the oath of 31 May 1851, the Committee of 1856 answered by Vallejo's order and the dated rolls, the Chancellorship as one office, Sherman's price and condition, Alvarado's Solon speech and death, the consent of 1873, the crossing of 1886 and the deaths to 1902. Every age and date I worked through agrees. Elias's ages (20, 21, 22, 26, 27) all fit a birth in the spring of 1824, and Pico, Sherman, Alvarado and Abigail check out too. No ledger quote or protected intent moved. Every `quote` and `more_quotes` on `origin/main` is still in the storyline word for word. The ledger only added quotes, and `canon_facts.toml` only gained records. The one canon sentence dropped from §8, Sherman's support for Victoria at Washoe, is still at L605. Two findings block the merge, and both are small to fix. Elias's answer to the charge names three finders, against the approved four. The unresolved list, the CR-028 register entry and two ledger notes still call the 1847–48 mechanics PROPOSED, although the author approved them on 10 December and the body now labels them APPROVED. The substantive items are one internal contradiction (where the convention sat), one approved beat that went missing (Martina's silence), stale Soberanes records in the storyline header, bible and registry, a ledger that states figures the storyline leaves OPEN, and one bible error about which customs house. I spot-checked about thirty historical anchors and found them sound, including Micheltorena's general title (Santa Barbara, 22 December 1844, per *United States v. Hensley*), the 1874 Hawaiian bench appointments, the Council House and Santa Fe expedition figures, the 1856 Committee chronology, and the Frémont, Carson, Sutter, Vallejo, Pico and Alvarado dates. Three small historical slips are listed under Minor.

## Blocking

**B1. Elias's answer names three finders, against the approved four.**
- *Location:* L355, "The secret was the finders' before it was the state's: three men found the gold and brought it to the government, and the government did not bring it to them."
- *What is wrong:* the storyline elsewhere names four finders: Elias, Caleb, Quiroz and Tumu (L292 "The seven are the four finders and the three men of the executive"; L303 "the find is not credited to Elias alone"; L1198 "the last of the four who stood at Big Bar"). This sentence is the public record of Elias's defence, and it drops Tumu. A reader cannot tell whether the record names three or four.
- *Evidence:* `CR-111` T-2, "Case A: the record names four finders, the legend names one … **Decided: Case A** (author, 11:58)". `CR-108` D-6, "the seven are the four finders plus Pico, Castro and Alvarado" (APPROVED). The new `AGENTS.md` paragraph says "the record credits four finders".
- *Fix:* "…four men found the gold and brought it to the government, and the government did not bring it to them."

**B2. The 1847–48 mechanics are still called PROPOSED, against the author's approval of 10 December.**
- *Location:* L2366, Unresolved item 5: "Cahuenga, the 1847 suspension, Trist's California article, the Buchanan–Vallejo Convention and the 1848 recognitions remain proposed".
- *What is wrong:* the body was relabelled. L275, L277, L287, L294 and L296 are now `[APPROVED — CR-028]`, but the unresolved list says the opposite. Three supporting records were not updated either:
  - `change_requests.json`, CR-028 `requirements`: still "its Cahuenga, suspension, Querétaro, Trist and Buchanan–Vallejo mechanics remain explicitly PROPOSED".
  - CR-028 `open`: still lists "Olompali casualties, including whether Caleb is wounded … debt service before first royalties". Item 5 itself says CR-108 resolved those.
  - `ledger.toml`: C-1846-STANDSTILL `open` still has "Put in writing at Cahuenga (1847, PROPOSED)". C-1848-SAUSALITO `open` still has "the 1848 grant and 1860 renewal are PROPOSED", but the 1848 grant is now APPROVED at L294.
- *Evidence:* plan §12, "10 December 2026, 10:20 … The PROPOSED labels in §1–§4 (18) are now APPROVED, and so are the ledger entries C-1847-CAHUENGA, C-1848-GUADALUPE, C-1848-BV, C-1848-BV-COMMERCE, C-1848-SAUSALITO and C-1848-UK-DECLARATION."
- *Fix:*
  - Item 5 becomes: "5. **The naval confrontation, resolved by CR-028 (approved by the author, 10 December 2026), CR-097 and CR-108:** Cahuenga, the 1847 suspension, Trist's California article, the Buchanan–Vallejo Convention and the 1848 recognitions are approved, and so are Querétaro, the October 1847 gold find and the six-month silence (CR-097). Resolved by CR-108: [as now]. Still open: Sloat's exact referral and the commission's survey."
  - In the CR-028 register entry, add an amendment note dated 10 December 2026, and drop the resolved items from `open`.
  - In C-1846-STANDSTILL `open`, delete ", PROPOSED".
  - In C-1848-SAUSALITO `open`, change the text to "the 1860 renewal is PROPOSED".

## Substantive

**S1. Where the convention sat contradicts itself.**
- *Location:* L1168, "walks up with him to the presidio chapel where the convention sat".
- *What is wrong:* L257 has the convention open "at the Casa de la Guerra on 18 May 1846". `canon_facts.toml` (`convention-1846-opens`) and the CR-108 register entry say the same.
- *Evidence:* plan §18.1 item 6 asks for "the chapel" as the setting. It does not move the convention there.
- *Fix:* "walks up with him to the presidio chapel, a street from the Casa de la Guerra where the convention sat."

**S2. Martina's silence, an approved beat, is missing.**
- *Location:* L1063, the funeral of May 1875.
- *What is wrong:* L661 says Alvarado forbade anyone to send for Elias. The storyline never says whether Elias learns this, and the approved answer is that he does not. Without it, the funeral loses the weight the plan says it keeps.
- *Evidence:* `CR-112` D-44, "nobody sends for Elias; he reads of it in the gazette and comes for the burial; Martina never tells him who forbade it" (APPROVED). Plan `P-12`, "Martina's funeral in 1875 keeps its weight: she never tells him who forbade it."
- *Fix:* after "…who stood beside him at the font are gone.", add: "She never told him that her husband forbade anyone to send for him in 1862."

**S3. The Soberanes records disagree with the amended storyline.**
- *Location:*
  - Storyline header L149 (CR-105 summary): "the 1877 parleys with Soberanes as naval aide".
  - `character_bible.md` L233 (`CT-SOBERANES`).
  - `character_bible.md` L256 ("serving at thirty as naval aide to the Governor-General's commissioner").
  - `character_bible.md` L470 (`CT-SILAS-CLAIMANT`, "while naval aide Rafael Soberanes … minutes it").
  - The matching `narrative_profile` texts in `character_registry.json`.
- *What is wrong:*
  - The body at L999 and L1019 now makes him the Asian station's chief of staff, sent to the commissioner as naval liaison.
  - Bible L233 labels the father's lost grant `[APPROVED — integration of CR-108–112]`. The same paragraph's CR-105 parenthesis then says "earlier rancho dispossession … remain **PROPOSED**".
  - Bible L233 also keeps "Naval academy entry in 1861", but L1019 has the Monterey examination at fourteen and the Polytechnic at Carquinez.
  - Bible L233 has "Manila gunnery service in 1873" (PROPOSED). It needs reconciling with L1019's "From 1872 to 1876, between cruises, he instructs at Mare Island".
- *Evidence:* plan §18.1 item 7: "§15's `CR-105` sentence is amended from 'naval aide'". Plan §18.2: "Soberanes as APPROVED — CR-108". The CR-105 amendment note in this branch reads "the storyline reads 'The station's chief of staff, Commander Rafael Soberanes, sent to the commissioner as naval liaison'".
- *Fix:*
  - In all five places, replace "naval aide" with "the station's chief of staff, sent as naval liaison".
  - In bible L233, delete "earlier rancho dispossession," from the PROPOSED list.
  - Replace "Naval academy entry in 1861" with "the Monterey examination of 1861 and the Polytechnic at Carquinez".
  - Add "(between his Mare Island years, 1872–76)" to the 1873 gunnery item, or drop that item.
  - Change the label "integration of CR-108–112" to "CR-108".

**S4. The ledger records conditions the storyline does not state, one of which the storyline keeps OPEN.**
- *Location:*
  - `ledger.toml` C-1852-SUPERINTENDENT `conditions`: "four bureaus and a revenue guard …", "a working 10% net royalty share for the Carquinez school (CR-108; MODEL)" and "a servant's office: …".
  - C-1855-FIRST-MINISTER: "dismissible by the President (CR-111 D-3, D-15)".
  - C-1851-CA-TREATIES: "eighteen treaties and nineteen tracts".
- *What is wrong:* the ledger's own rule says "Record only what the storyline states". None of these is in the storyline. Unresolved item 6 (L2367) also says the school's royalty share "stays OPEN", while the ledger gives 10%. The "dismissible" reason is the one the author called weak (plan §16, concern 2), and the storyline replaced it with Vallejo's three reasons.
- *Evidence:* `CR-108` D-8, "Statutes as background, **not for the page**; … the four bureaus and the Carquinez school's 10% share of net royalties (tagged `MODEL`)". Ledger header rule 1.
- *Fix:*
  - Move the bureaus, the 10% (MODEL) and "nineteen tracts" into each entry's `open`, as "CR-108 D-8 / D-9, background not in the storyline; the share's amount is OPEN in the storyline (Unresolved item 6)".
  - Delete "a servant's office" and "dismissible by the President".

**S5. The bible puts the 1844 customs house at Santa Barbara.**
- *Location:* `character_bible.md`, the new CR-108–112 note for Pablo de la Guerra: "Teaches Elias the customs house at Santa Barbara in 1844."
- *What is wrong:* L226 says "Elias rides alone to Monterey and finds work … for the customs house, under Pablo de la Guerra". L567 says "de la Guerra, who taught him the customs house in 1844". The CR-108 register entry says "the customs house under de la Guerra".
- *Fix:* "Teaches Elias the Monterey customs house in 1844."

## Minor

**M1.** L236 ends "Caleb, still in Sutter's service, tells him who spoke for him." After "and Elias does", "him" reads as Elias. Plan §12 (07:43) says "Caleb … tells Sutter who spoke for him." *Fix:* "…tells Sutter who spoke for him."

**M2.** L299: "Vallejo gives him the letter and nothing else." The sentence before has Vallejo bring two papers, so "nothing else" seems to deny the *Globe*. The meaning is that he gives no pardon. The plan §9 cross-check already flagged this exact phrase. *Fix:* "Vallejo gives him the letter and no pardon."

**M3.** L537 recalls "the advice a boy gave Castro at Gavilan ten years before, to hold the water and the guns and let them come down." The Gavilan paragraph (L254) has the guns and the coming down but no water. The bible's `CT-CASTRO` note repeats the recalled version. *Fix:* in L254, after "on the plain where the Americans' glass can see them", add ", to hold the water below the peak".

**M4.** Small arithmetic slips:
- L887, Vallejo leaves office in November 1867 "in his sixtieth year". He was born in 1807 (`canon_facts.toml`), and L1198 has him "at eighty" in August 1887, so he is sixty. *Fix:* "at sixty".
- L567, Alvarado is at Monterey "a year after his house … was sold over his head". The foreclosure was in February 1855 and the Council sits in late 1856. *Fix:* "less than two years after".

**M5.** L1165 does not give the year. The new event `last-crossing-1886` therefore matches no line in the storyline, so the date is not actually guarded. The other six new events each match at least once. *Fix:* "Elias makes one last crossing to California in 1886, for the fortieth anniversary of the proclamation." The second pattern then matches.

**M6.** At L1019, Soberanes's rank ("chief of staff of the Asian station since 1877"), which the author approved on 11 December (plan §18.2), sits inside a sentence still labelled bare `**[PROPOSED]**`. *Fix:* move the rank clause into the `[APPROVED — CR-108]` text that follows, or put `**[APPROVED — CR-108]**` before "chief of staff".

**M7.** L1079 (pre-existing, but the Abigail strand it refers to was rewritten): "Silas … born in 1851 before the marriage to Abigail Merritt". Elias never marries Abigail, and Silas is born after her August wedding to Pruett. *Fix:* "Silas, his eldest son, born to Abigail Merritt in 1851, before his marriage".

**M8.** L240 names "Solano" in the list of Vallejo's allies before the same paragraph introduces him as Sem-Yeto. Plan §12 item (4) asks for the introduction at first mention. *Fix:* "…are Solano, the Patwin chief, and Camilo Ynitia…", and shorten the later introduction.

**M9.** Editorial pointers in the prose: "(§5)" at L261 and L457, and "California's are below" in the `[OPEN]` at L636. *Fix:* "…and the Naturalization Act of 1849." / "**[OPEN]** Exact instruments, and the participants on Hawaii's side."

**M10.** L626 (`PROPOSED — CR-064`) says "what a foreigner may not do is … command its men". L537 says "a declared resident may hold a militia commission", and Sherman is a foreigner who has declared. *Fix:* "what a foreigner who has not declared may not do…"

**M11.** The storyline header L43 (CR-034 summary) still says "Seven people know of the October 1847 find … (both PROPOSED, with CR-028)". The seven are approved by CR-097 and `CR-108` D-6. The header also has no CR-108 to CR-112 summary line, although most CRs since CR-091 have one. That is optional. *Fix:* "Seven people know of the October 1847 find (APPROVED, CR-097, CR-108) and the opening is managed (PROPOSED, with CR-028)".

**M12.** Attributions that disagree:
- L1275 labels the 1888 statute and Sherman's Commissions Board `CR-038` only. The CR-112 register requirement and C-1857-SHERMAN `open` attribute it to "(CR-112)". *Fix:* add `<!-- CR-112: Sherman keeps the Commissions Board -->` beside the sentence, or cite CR-038 in the ledger.
- `character_registry.json` `CT-FREDERICK-KOHLER` gives `source_authority` `CR-111`, but the storyline labels Kohler `CR-109` (L330, plan §14.1). *Fix:* `["CR-109", "CR-111"]`.
- The `AGENTS.md` paragraph says "Vallejo … settles Soscol by act". In the storyline the Assembly settles it and Vallejo conveys. *Fix:* "Vallejo, President 1850–1867, has Soscol settled by act".

**M13.** History, L242: Alvarado "keeps the anniversary of his taking of Monterey in 1836 … in the last third of November". Monterey fell on 3–4 November 1836, and the free state was declared on 7 November. *Fix:* "Home from the tour, Alvarado keeps, late, the anniversary of his taking of Monterey in 1836…"

**M14.** `historical_background.md`, new section:
- It calls Halleck a "Monterey lawyer". He practised in San Francisco, as L626 says. *Fix:* "San Francisco lawyer".
- The Jessie entry calls her 1891 Los Angeles house an anchor but does not flag a divergence: historically the Frémonts had moved to Los Angeles in 1887–88, and she was there when he died. The storyline has her go west only in 1891. *Fix:* add "*Divergence:* she goes west only in 1891, after his death."

**M15.** `planning/part_i_plan.md` is re-dated "11 December 2026 (integration of CR-108–CR-112)" and claims the storyline as its authority, but it still has things the storyline contradicts:
- Elias "marries Kaiulani in February 1857" (canon: November 1858, `character_bible.md` L15).
- "Birthplace … remain open" (settled by CR-066: Franklin).
- The Comparison "opens on 'Now, at once'", which plan §9 records as not confirmed in the source.

*Fix:* "marries Victoria in November 1858"; "birthplace settled by CR-066 (Franklin)"; "It opens on Lincoln telling her to come at once".

## Disposition (drafter, 11 December 2026)

All findings applied on `integration/cr-108-112`, for the author's check in the pull request:
- **B1, B2, S1–S5, M1–M9, M11–M15** as proposed.
- **M6:** the sentence is split, so the rank sits in its own `[APPROVED — CR-108]` sentence and the operation stays `[PROPOSED]`; "after his death" now reads "after Marcus's death".
- **M10:** reworded beyond the proposal, because the vote follows the declaration (`CR-109` D-38) and a declared resident may hold a militia commission, but no foreigner may hold a lode: "what a foreigner may not do is hold a lode or sit in an office of the Republic, and until he has declared he may not vote or command its men."
- **S4:** C-1855-FIRST-MINISTER loses the whole condition "settles between sittings … dismissible by the President", since neither half is in the storyline.
- **M15:** the same marriage date was also wrong in the rebuilt `planning/elias_rise_to_power_1844_1861.md` table, and is corrected there too.

Preflight 7 of 7 after the fixes.
