# CR-111 outline, revision 1 — fresh-context canon check

Checked against `main` at `92b3dbd` (PR #104 merged) and the project drafts `CR-108` rev 8, `CR-109` rev 4, `CR-110` rev 7 and `CR-109-review-2.md`. Nothing in the repo or the project was changed.

**Status (9 December 2026).** The author approved the recommended fixes at 11:30; they are applied from revision 2 of the outline onward. This file records the check as it was made on revision 1.

## 1. Summary

The ladder's facts for R0–R8 mostly match `CR-108`/`CR-109`/`CR-110` and `main`, and every age in the table is consistent with a birth "about 1824". Two things contradict APPROVED canon outright: Caleb's last words, and premise A6's claim that Elias makes no friend after the crowd knows his name. R9 runs the events of 1855–56 out of order: Elias is only First Minister when the second Committee rises, and the Chancellorship comes after November 1856. Several rows present as fact what is only PROPOSED in `CR-109` (the pardon, Castro's pay, Sonora, the oath of 31 May 1851) or is the outline's own (the Olompali veterans as a "personal following", attributed to `CR-074`). One citation (`CR-028` B7) points at an ID that does not exist on `main`. Premises A1–A3 need hedging against approved lines that say the founding did not rest on one man, that the find "is not credited to Elias alone", and that he was Castro's man in the Pico–Castro rivalry.

## Blockers

**B1. Caleb's last words are misquoted.**
- **Location:** header ("`CR-022` (Abigail, Silas, Caleb's last words)"); section D, Caleb: "Tell Eli I stopped it", `CR-022`.
- **Problem:** Canon has different words, three ways incompatible with the outline's.
  - `master_storyline.md` L1011 (APPROVED — CR-022): "Dying in Silas's arms, he says: \"Don't give it.\""
  - `character_bible.md` line 191: "His last words, “Don’t give it”, sustain the public lie." Also L2091, `CR-107.md` line 109, `CR-101.md` line 33.
  - Elias is already dead: bible line 20 "**Died:** August 1887"; Donner is "October 1887" (L1011).
  - L298: "she alone calls him Eli". Caleb does not use the name.
  - "Tell Eli" and "stopped it" were searched across the whole repo: not found.
- **Fix:** Quote "Don't give it" (L1011) and rebuild the arc's "far end" on it: the man who said *don't* at Olompali ends on a *don't* addressed to Elias's son.

**B2. Premise A6 is contradicted by approved friendships made after 1848.**
- **Location:** A6 ("Every friend he has was made before the crowd knew his name… the CR tests whether he gains another friend"); section D.
- **Problem:** Canon already answers the test, inside the outline's own span.
  - Lot, autumn 1849. L296: "becomes the beginning of a lasting friendship". L315: "Lot remains Elias's personal friend and occasionally his most uncomfortable mirror". Bible line 32: "He forms a close friendship with Lot". Registry `CT-LOT` link `friend → CT-ELIAS`.
  - Manjirō, about 1849–50. L326: "They become friends, and Elias helps him arrange or finance the voyage home". Registry link `personal_friend`.
  - Hikozō, 1851. L328: "The boy finds shelter in Elias's household and begins forming bonds".
  - Victoria, 1854. L311: "Their affection begins with long conversations about the security of small nations".
  - L298 dates the name: by 1849 Abigail "seeks out the famous young man she once mothered".
- **Fix:** Narrow A6 to what canon supports: after 1848 he makes no new friend *among Californians*; the friends he gains are outsiders (a Hawaiian prince, a Japanese castaway) who owe him nothing at home. Or drop the "test" and state the Lot and Manjirō exceptions.

## Substantive

**S1. R9 order of events; Elias is not Chancellor when the Committee rises.**
- **Location:** R9 title and "What they give"; Q-1.
- **Problem:** Canon's order is:
  1. L390: "By late 1855 President Vallejo names Elias **First Minister**… without transferring the presidency."
  2. L392: the Committee, "In May and June 1856, while Elias is occupied by negotiations in Honolulu".
  3. L394: the declaration at Honolulu on 31 July 1856.
  4. L398: "California's assembly ratifies the Articles in September, narrowly; Hawaii's legislature ratifies in November".
  5. L398: "The equal member delegations of the Confederal Council elect the Chancellor, and Elias takes that office."
  
  If the CR ends at the Committee (Q-1's suggestion), the Chancellorship and "Vallejo signs beside the minister he named" (31 July) both fall outside it.
- **Fix:** Reorder R9 to First Minister → Committee → Confederation → ratification → Chancellor. Decide Q-1 knowing that a June 1856 ending leaves only the First Ministry and the armed force as gifts.

**S2. "A wife" is outside the span, and Victoria does not "enter" at R9.**
- **Location:** A6; R9 ("Victoria enters as the one who negotiates against him").
- **Problem:** L319: "In **November 1858**… Elias and Victoria marry". She enters earlier: L300 (1851) "She is about thirteen; theirs is a passing, entirely non-romantic introduction"; L311 (1854) as above. L313 has her refuse Pearl Harbor in the 1855 Treaty of Honolulu.
- **Fix:** "a wife" becomes "a courtship". Victoria's first appearance is 1851 or 1854 (R8/R9 boundary); her negotiating against him begins in 1855.

**S3. R5 credits `CR-074` with a "personal following" it does not contain.**
- **Location:** R5; header ("the Companies of 1846 and the Roll of Deeds").
- **Problem:**
  - `CR-074.md` line 274 (K1): "The founders of 1846 are not a company."
  - Line 284 (K4): "The roll of deeds opens with **the dead of Olompali**, by name, not with Elias". The roll belongs to the Act of 1888.
  - Line 280 (K3): Ynitia's men fight "under their own headman, beside the Republic's men and not in their ranks". L234 (APPROVED): "his men hold their own ground beside the Republic's."
  - "Companies of 1846" is `CR-108`'s phrase; `CR-074` says "founding companies". No veterans' following of Elias was found in `CR-074`.
  - "Ynitia's men choose to follow the man who reads the ground aloud" is `CR-108` A4.1 (`S11`), a draft, and sits uneasily with K3.
- **Fix:** Mark the following as PROPOSED by this outline. Cite `CR-108` A4.1 for who follows him, and `CR-074` K3–K4 only for the two companies and the roll. Resolve "follow him" against "under their own headman".

**S4. Phantom citation `CR-028` B7, and the wrong year.**
- **Location:** A3 ("his method of 1846… (`CR-028` B7)").
- **Problem:** `book-agent/revision/CR-028.md` on `main` has 53 lines and no B-items. `CR-108` rev 5 already removed "phantom `CR-028` internal IDs (`A2`, `B7`, `B8`, `OPEN-028-06`)". The text exists only in the older project doc `claude/CR-028.md`: "give the stronger party a story it can tell itself", about Washington in 1847–48, not 1846. The nearest line on `main` is L247: "a way to call the peace something other than surrender".
- **Fix:** Cite L247, or `CR-110` F2 (Gavilan, 1846) and `CR-108` A3.3 ("say yes without losing face"). Say "stronger party" and fix the date.

**S5. Rows presented as fact that are only PROPOSED in `CR-109`.**
- **Location:** R7, R8, section D.
- **Problem:**
  - "pays Castro's men": `D-21` PROPOSED, and dated "in the spring of 1849", not October 1848.
  - "Vallejo: the pardon asked": `D-10` PROPOSED, dated "In 1848, the day Vallejo hands him Carson's letter".
  - "Caleb is jeered… at Sonora" / "1850: he takes the jeers": `D-9` PROPOSED.
  - "The oath of 1851": `D-12` PROPOSED.
- **Fix:** Label each PROPOSED (`CR-109`), and move Castro's pay to R8 or re-date R7 as "1848–49".

**S6. R7 says the country credits Elias with the find and the decree; canon shares the credit and names a different grant.**
- **Location:** R7 ("He is the man who found the gold… Opens the gravels on a published rule").
- **Problem:**
  - L257 (APPROVED): "the find is not credited to Elias alone." The same line gives the public cost: "a charge he can answer but never erase: that he registered his claims on state secrets."
  - The decree is the government's (L257, L262). Elias "is appointed Director of Mines in late 1848" (L264), which is the actual gift of that year and is missing from the row.
- **Fix:** Add the Director of Mines appointment as what is given. Mark "the man who found the gold" as the public legend, against L257.

**S7. R8 overstates who gives the Superintendency.**
- **Location:** R8 ("A hundred thousand strangers… the Superintendency").
- **Problem:** L282: the convention of 1852 establishes it. `CR-109` A4.1 (draft) has that convention "elected… on the roll of 1851, apportioned by the old districts, so the mining counties are under-represented". `CR-109-review-2` `ST-3` calls it "a minority's vote". The oath class of 31 May 1851 is "thousands (`MODEL`)". The "hundred thousand" (L262) sits in a paragraph labelled PROPOSED — CR-034.
- **Fix:** Giver = the convention of 1852. Keep the strangers for the oath, and for the ratifying vote only if `ST-3` B is approved.

**S8. R4 "Nothing" omits a canon gift at Santa Barbara.**
- **Location:** R4.
- **Problem:** L230: "Elias represents the Carquinez district, one of two recently naturalized foreigners elected to attend. He writes much of the defense and customs scheme". L232 has his name on the declaration. The Carquinez election is his first mandate from voters, and the ladder has no rung for it.
- **Fix:** Give = a delegate's seat and a signature. What is refused is his plan in his own mouth (`CR-108` A3.2–A3.3).

**S9. "Each receives exactly what was written down and loses what was not" does not fit Tumu or Hartnell.**
- **Location:** section D, "Sutter, Quiroz, Tumu, Hartnell".
- **Problem:**
  - Tumu: `CR-108` A6.4 (`T-8` Case B, APPROVED in draft): "Elias restores *\"no camp, flume or road without the council's leave\"* in the Treaty of the Upper Mokelumne." In 1852–53 his council wins the flume case (A6.7). He keeps the unwritten leave; the other seventeen nations lose it.
  - Hartnell: nothing was written to him. He "is **not** told" (A5.7).
  - The line fits Sutter (A7.3) and half fits Quiroz (A5.4).
- **Fix:** Reword per person, or restrict the sentence to Sutter and Quiroz.

**S10. Alvarado "who left the city" and Q-6's motive are not in `CR-110` and run against the drafts.**
- **Location:** section D, Alvarado; Q-6.
- **Problem:**
  - `CR-110` A0.4 gives the leaving to Plutarch's Solon. Of Alvarado it says only that he "lives to see his godson govern through the constitution he made."
  - Q-6's cause is backwards on both counts. The Sobrante was Micheltorena's grant to Sutter, not Alvarado's (`CR-108` A7.3); Alvarado "wants him humbled" (A2.3), and Sutter calls the voiding "his godfather's revenge by statute". The Mariposa ruling holds "the grantee's undertaking against sale void" (`CR-110` F7), which vindicates Alvarado's sale.
  - L292 (APPROVED — CR-035) has Alvarado sponsoring the school at the 1852 convention.
- **Fix:** State the withdrawal as PROPOSED by this outline, and find another cause.

**S11. "By 1852 no other man is needed" conflicts with `CR-109` as drafted.**
- **Location:** section D, Alvarado.
- **Problem:** `CR-109` A0.4: "the government acts *on his figures*". Set piece 5: "(1852; Elias silent): a delegate from the southern mines arguing… in his own words". L353: "Elias continues to direct money more readily than he can command troops."
- **Fix:** Tie the sentence to Q-3/Q-4 as a proposed amendment of `CR-109`, as section E already does for A0.2 and `D-12`.

**S12. Premises A1–A2 are weakened by approved lines.**
- **Location:** A1 ("He never seizes any of it"); A2 ("he belongs to none of its rivals"); the first author quote ("depended on him personally").
- **Problem:**
  - L159: "His accomplishments depend on friendships… not on solitary genius."
  - Bible line 34: "he is not infallible or ubiquitously prescient."
  - L218: "His judgment earns him a patron in Castro"; L220: "Castro's surveyor and adviser". He is Castro's man in 1845–46.
  - L238: critics "accuse Elias of furnishing an invading navy". He has domestic enemies by 1846.
  - L257: he registers private claims under the silence. `CR-108` A4.1 has him "overrule older men" at Olompali.
  - L385: the Defense Law of 1855 makes the "regular forces" of 1856 conscripts.
  - L336 (1858): "an achievement of diplomacy rather than an inevitable triumph of Californian charm."
- **Fix:** Add a canon tension, or hedge: he belongs to Castro's and Alvarado's north until 1846; "never seizes" excepts the claims and the knoll.

**S13. A5's list: Castro was won first; Soberanes and Silas are outside the span.**
- **Location:** A5.
- **Problem:** Castro is "Elias's first Californian patron" (bible line 561); his resistance comes only from the drafts. Soberanes is born 1847 and Silas late 1851, so they are 9 and 4 in 1856. Victoria is in love with him (L317: "She turns down both suitors for him"); what canon gives is unease (L311: "his certainty already makes her uneasy").
- **Fix:** See section E of the canon answers below.

**S14. "A memory that loses no one" is not what L172–L207 gives.**
- **Location:** A4; Q-8.
- **Problem:** L174: he remembers "a route, the shape of a ridge or a passage read aloud". Bible line 36: "His memory produces specificity, not clairvoyance." Memory for names belongs to Silas (bible line 462, APPROVED — CR-105): "frightened men stand when he is with them, and he never forgets a name". "The verdict spoken first" is bible line 36 and `CR-108` A0, not L172–L207.
- **Fix:** Mark the people-memory as PROPOSED. Decide whether Silas inherits it or the trait moves.

**S15. "The only one who knew the boy."**
- **Location:** section D, Carson.
- **Problem:** `CR-110` A0.5 says "Of the three" (Sutter, Frémont, Carson). L195 has Abigail keep house for the boy at thirteen, and she is in the same list.
- **Fix:** "the only one of the Californian story who knew the boy at Taos".

## Minor

- **M1.** "After R9": canon's word is "dictatorship", and the charge is aimed at the plan: "portray the confederation as Elias's plan" (L392). It predates his use of force.
- **M2.** B5 "He refuses the chair": L282 says "Elias has no presidency"; L351 "does not become president". No offer or refusal was found. Label PROPOSED.
- **M3.** A7 "having already heard of Thorne": L262 says they land "with a paper naming the law", not with his name. L298's "famous young man" supports fame by 1849.
- **M4.** "`L172`–`L207`": L172 is blank; §1 begins at L171, its text at L174.
- **M5.** Section D, Caleb, "the one man who still says *don't*": bible line 184 says "among the few men permitted to… tell him he is mistaken"; Lot and Sherman also dissent.
- **M6.** R7 packs mid-1848 (Vallejo's return; Larkin "brings the ratified convention to Monterey in June", L251), October 1848 and spring 1849 under one date.
- **M7.** R2: canon says he "helps persuade" (L218). The solo win is `CR-108` A2.2 (draft).
- **M8.** Header: `CR-108`'s and `CR-110`'s decisions are approved in the drafts, but neither is on `main`. On `main` Quiroz and Tumu are unnamed (`identity_state: approved_concept_identity_unresolved`), and Sutter and Hartnell have no life after 1848.
- **M9.** Section E, `CR-107`: Book I has "4 Core POVs" (`CR-107.md` line 109) with spine "**Elias** + **Victoria**" (line 82). Victoria's point of view is available for 1855–56.
- **M10.** R8 "Quiroz sells and goes home": the sale is 1852; home is "Álamos (1853)", one year outside the row.

## Canon answers to the outline's questions

**Q-5, Caleb in May–June 1856.**
- Canon says: bible line 195 (APPROVED — CR-091, CR-092): "Marries… **Soledad Escobar**… in 1856–57 after meeting her during 1854–56 border patrols". `CR-091.md` line 109 dates the patrols "`c.1854–56`", against "Anglo squatters and Sonora-bound filibusters", on "the San Diego road". L2091: "Caleb married about 1856".
- Draft says: `CR-108` `D-18` (approved in draft) has his mounted police of 1851 lead into those patrols. `CR-109` `D-7`/`D-20` (approved in draft) make Castro the army's general to 1860 and Marcus chief of the General Staff from 1855, so the "regular forces" of 1856 are Castro's.
- Not found: Caleb at San Francisco, or any part of his in breaking the Committee. Canon names only Sherman (L392).

**Q-6, Alvarado after 1848.**
- Canon says: Querétaro with Elias, December 1847 (L247); sponsors the school in 1852 (L292).
- Draft says: `CR-110` F7 (the Mariposa sale) and A0.4 (Solon).
- Not found: any office, withdrawal or death after 1852. Nothing contradicts a withdrawal. See S10 on the proposed cause.

**Q-9 and R8, Abigail.**
- Canon says (L298, APPROVED — CR-022): arrives 1849; "she alone calls him Eli", so the outline's "the one who calls him *Eli*" is correct. "Her father dies in the cholera of 1850"; "They become lovers, but in 1851 Elias sails for Honolulu"; "Abigail finds that she is pregnant and does not tell him. Only Caleb knows." She marries Henry Pruett; "Silas is born late in 1851".
- Bible line 38: Silas is "hidden from him until 1863". "Caleb carries the secret" is correct.

**Q-3, 31 May 1851.**
- Canon says: the only 31 May is 1846 (L232). "In 1851 Elias sails for Honolulu" (L298, L300), with no month.
- Draft says: `CR-109` `D-12` (PROPOSED): the oath at Sacramento, "Elias is not on the platform". `D-13` (PROPOSED): "In June 1851 Elias sails". He can be at Sacramento that day only under the draft.
- Not found: Vallejo on the platform. That is the outline's own.

**Q-1 and R9.**
- Order as in S1. He is First Minister, not Chancellor, at the Committee.
- All from L392: "a combined personal dictatorship" (wording exact); Sherman "sides with constitutional government"; "rallies regular forces and loyal citizens" (exact); "He has now used organized force against Californians in defense of laws whose administration he increasingly dominates" (exact).
- `CR-072-party.md` line 106: the Committee was aimed at Broderick's machine, which "survives because of Elias, and Broderick owes him that."

**1852 ratification and a revenue guard.**
- Not found on `main`: any ratification of the 1852 constitution (L282, L351, ledger `C-1852-CONSTITUTION`), or any customs, harbour or revenue guard. The only harbour office is L262's "harbor master". `ST-1` and `ST-3` are right on both.
- `ST-3`'s quotation "the assembly reorganizes government at Monterey" is not on `main`. L351 reads "the constitutional convention at Monterey reorganizes California's government".

**Victoria: first meeting and marriage.**
- 1851, aged about thirteen (L300); L396: "He has known her since she was thirteen". Affection from 1854 (L311). Married November 1858 (L319).

**Friendships canon dates after 1848.**

| Person | When | Canon's word |
|---|---|---|
| Lot | 1849 | "lasting friendship" (L296) |
| Manjirō | c. 1849–50 | "They become friends" (L326) |
| Hikozō | 1851 | sheltered "in Elias's household" (L328) |
| Alexander | 1849– | "the political ally" (L315) |
| Victoria | 1854– | affection, then courtship (L311) |
| Marcus Vance | c. 1849– | colleague: "complements and sometimes contradicts" (bible line 202) |
| Genth | 1851 | salaried chemist whose unwelcome report Elias prints (L269, L364) |
| Sherman | 1856 | "professional respect and disagreement" (L392) |
| Ericsson | c. 1855 | patron and engineer: "confidence develops" (L373) |
| Broderick | 1856 | debtor, "owes him that"; `CR-109` (PROPOSED) calls him "the Republic's… first friend among the newcomers' leaders" |
| Wyllie | 1855–56 | opposite negotiator (L390) |
| Ralston | 1861 | takes the Republic's oath that year (bible line 307), outside the span |
| Soberanes | born 1847 | later subordinate, outside the span |

**E, the six "not won".**
- Caleb: consistent (bible line 184).
- Vallejo: consistent, "irritation at Elias's disproportionate influence" (bible line 575).
- Castro: won first as patron; "not an automatically grateful patron" (line 561). Resistance is draft only.
- Victoria: loves him and is uneasy (L311, L317).
- Soberanes: born 1847, enters Carquinez 1861. The off-page design note at bible line 250 fits: "treats personal charisma as unverified noise". Any resistance falls after 1861, not in 1841–56.
- Silas: born late 1851, learns his parentage in 1863. Outside the span.

## Canon the outline could use

- L230: the Carquinez district elects him delegate in 1846, his first mandate from voters.
- L264: Director of Mines, late 1848, the actual gift of that year.
- L298: "the famous young man" by 1849, for the name arriving first.
- L398: California ratifies the Articles "narrowly" in September 1856, months after he breaks the Committee. The mass's gift has a margin.
- `CR-072`: breaking the Committee makes Broderick a debtor. `CR-021.md` line 183: "San Francisco is the city that defied him."
- L371: "some correctly warn that public dependence is becoming personal dependence". This is canon's own mechanism for the following.
- L181: "the vulnerability of a system inseparable from one man's will", the Colonel's lesson that the author's second quotation echoes.
- L311: Victoria's unease in 1854.
- Bible line 462: Silas's gift with frightened men and names, for inheritance.
- L717 and L1263: the later cult ("the Republic's school readers print Elias's *Two Houses*"; "broadcasts the founder's voice each year"), for B6's "the schools' founder is the cult".
- Draft-only, for labelling: Hartnell "calls it being used" (`CR-108` A5.7); Sutter at Hock Farm to 1880 (`CR-110` `D-25`); Quiroz to 1875 and Tumu to 1888–89 (`CR-108` `D-34`, `D-35`); Carson's letter buried in the Plutarch (`CR-110` `D-31`).

## Checked and clean

- **Ages.** "born about 1824" (L174); "twelve" in summer 1836 (L186); "thirteen" in spring 1837 (L191); "about sixteen" by 1840 (L201); "aged twenty" in autumn 1844 (L216); "about thirty-four" in November 1858 (L319). All nine ages in the table fit. `CR-108` gives 16, 17, 20 and 22 at the same points.
- **Quotations exact.** "No one follows a seventeen-year-old book-boy" (`CR-108` A0.2, hyphenated); "what Caleb says the boy said" (set piece 3); "I have enough men who agree with me" (A2.5); "It worked. Don't do it again." (A4.1); "None is won by speeches" (`CR-109` A0.2); both L392 quotations.
- **Line numbers.** L282 ("Elias has no presidency") and L392 hold on `main`.
- **R0–R3, R5–R6 events** match `CR-108` A1–A5: the shout and the Tejano boy; the Llano and the count at dawn; *son* to *Elias* at Paso del Norte; the pickets at Providencia; the mercy to Sutter; the font, the table and the rancho; Alvarado's proverb; Solano's compact as Vallejo's grievance; Caleb's wound; the no-parole exchange; Vallejo and Hartnell not told; the hairline; Caleb's parity.
- **R8** Sobrante voided in 1852 and Quiroz's sale (`CR-108` A7.3, A5.4); Abigail and Silas in 1851 (L298).
- **`CR-110`.** F1 (autumn 1844, "a story before Elias has a country"); Solon and Poplicola as Alvarado and Vallejo (`D-17`); Carson's letter carried by Vallejo in 1848.
- **Header.** `CR-066` (the Colonel, L179–L181); `CR-091` (patrols 1854–56); `CR-022` (Abigail, Silas); §8 (First Minister 1855; Committee and Confederation 1856); `CR-109` `D-12` and set piece 5; `ST-1` and `ST-3` exist as described.
- **Section E.** L282 and L392 are untouched by the outline; point of view stays Elias's and Caleb's, as `CR-109` A0.6 has it.

## Not checked

- The author's three quoted messages and their timestamps: no source was available to me.
- Real-world history and section G's research list: excluded by the brief.
- `CR-034`, `CR-073` and `CR-066` beyond the lines quoted; `change_requests.json` approval records for individual decisions; the financial workbook.
- Older project snapshots other than `claude/CR-028.md`, which was read only to trace B7.
- Whether `CR-108`'s "follow the man who reads the ground" was reconciled with `CR-074` K3 in `CR-108-review-2.md`: that review was not read.
