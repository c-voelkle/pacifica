# CR-108 revision 7 — fresh-context review

**Verdict.** Revision 7 is close to integrable. The Book I opening has a clear order and a strong hook, the Jornada and the Council House now give Elias agency, and most storyline citations match the quoted canon. Four things must be fixed before integration. (1) The "first signed" date of the Upper Mokelumne treaty misreads `CR-071` I-51. (2) `## B` tells the integrator to write the 1836 mirror into §17, which `D-25` forbids. (3) The standalone merge check is false now that `T-9` amends the draft `CR-107`. (4) One of the two "Hawaiian nobles" of `D-32` was not a noble in 1874–76. Revision 7's new material also introduced several substantive errors. The *Hist.* analogue for Tumu's ditch case is on the wrong side of the river. The lease rule is confused with the consent rule, against `L283` and `L737`. A four-for-seven exchange is called "strict parity". Elias's "before I held any office" is false on canon's own facts. Quiroz's pledge collides with `L262`'s $4 licence. The new decisions `D-31`, `D-34` and `D-35` have no integration targets in `## B` or `## E`. Most stale counts have been corrected in §A and §E, but the decision rows `D-9` and `D-18`, and the status of `D-20`, still carry the old text.

## Blockers

**B1. The Upper Mokelumne treaty is called "the first of the eighteen" in April 1851, but CR-071 offers no such reading** (§A6.2 "The first signed"; `T-10` Case A; `D-33`; §E `C-1851-CA-TREATIES`).
- *Problem.* The draft calls April 1851 "the *first signed* reading" of I-51. I-51 (CR-071-I-map line 63) allows two readings: "one of the first" or "signed seven months earlier than historically". Line 230 spells them out: "either one of the first signed or signed about seven months earlier than in our timeline (February 1851, before Camp Fremont's of 19 March)". April 1851 falls after Camp Fremont (19 March 1851). So it fits only the "one of the first" reading, which contradicts `L283` ("his people sign first"). The other seventeen treaties keep their historical dates in `homelands_1887.toml` (CR-071 line 231).
- *Fix.* Take one of two options and write it into §A6.2, `T-10`, `D-33` and §E. (a) Date the treaty February 1851, which is CR-071's own "first signed" reading, and change "five months before" to "seven months before". (b) Keep April and state that no treaty precedes it: the Republic's commission opens only after Vallejo refuses the volunteers (`L283`), so Camp Fremont's treaty (and the Mariposa War behind it) does not fall on 19 March. Then mark the dates in `homelands_1887.toml` as historical labels, not storyline dates. Option (a) is the cheaper one.

**B2. `## B` orders an 1836 mirror at Puʻuloa that `D-25` forbids, and `D-20` is stale** (§B, bullet `L870`–`L876`: "the 1836 mirror stated once"; `D-20`; §A0.5; §A9.5).
- *Problem.* Approved `D-25`, §A0.5 and §A9.5 all say the Chronicler "at Puʻuloa … states the facts and says nothing". The §B bullet for `L870`–`L876` tells the integrator to state the mirror there once. `D-20` still reads "the Council House kept to canon's single sentence" (superseded by `D-26`) and "set side by side once". `D-25` claims to amend `D-20`, but `D-20`'s text and status are unchanged. There is a second problem. The line drawn at Olompali ("fought for a province's right to govern itself against armed men from a stronger nation") is not the 1836 rule (decree over a province's own assembly) that §A9.5 says was "drawn once, at Olompali". The 1836 rule is now drawn nowhere, so the reader has to make that connection unaided. That may be intended, but the file should say so.
- *Fix.* Change the §B bullet to "the facts of the four steps; no mirror (`D-25`)". Rewrite `D-20`: drop the Council House clause and replace "set side by side once" with "not drawn at Puʻuloa; the Olompali flash is the only forward line (`D-25`)". Mark the row "amended by `D-25`, `D-26`". In §A9.5, change "The Chronicler drew the line once, at Olompali" to "The Chronicler's only forward line was at Olompali; the 1836 rule is left to the reader".

**B3. The standalone merge check is false** (status block: "this CR can merge on `main` without any unwritten CR … independent of the pending narrative-architecture PR (#104)").
- *Problem.* `T-9` Case B and `D-24` amend `CR-107`'s Book I row and `sierpinski_structure.md`. `CR-107` is a draft on `draft/cr-107` (canon excerpt heading), and #104 appears to be that architecture PR. `D-29` and `D-36` also hand the Plutarch's end and the whole Carson–Sutter–Frémont arc to `CR-110`, which is unmerged. The "Next" line itself requires the order `CR-107`, `CR-108`, `CR-110`.
- *Fix.* Replace the check with "Depends on `CR-107` (draft) for the Book I row it amends (`T-9`); cross-references `CR-110` (draft), which depends on this CR. Integrate `CR-107` → `CR-108` → `CR-110`; if `CR-110` is not integrated, `D-29`'s burial line and `D-36` stay as forward references." Remove the claim of independence from #104, or state what #104 contains.

**B4. John Adams Cummins was not a noble in 1874–76** (§A9.2, `D-32`, `T-6` Case B, §E `C-1874-ORDINANCES`; Sources "`VERIFY` whether as noble or representative").
- *Problem.* "Noble" is a term of art in canon. `L868` has "the nobles Kalākaua brings to the Queen's side", meaning members of the House of Nobles. Cummins was elected to the House of Representatives in 1874. He sat in the Nobles only in 1890 (ex officio, as minister) and from 1892. He was aliʻi by descent, through his mother, High Chiefess Kaumakaokane Papaliʻaiʻaina (see Spot-checks). He also voted against Emma in the 1874 succession election. `T-6` Case B would put "two … Hawaiian nobles" into `L870` and `CR-027 B5`, and that phrase is false for one of the two named men.
- *Fix.* Change the wording to "a noble and an aliʻi" or "two sugar-allied aliʻi (one a noble since 1845)", or have the confederal cabinet appoint Cummins as a representative of the 1874 House. Close the `VERIFY` with the answer: representative. Keep the Emma irony, which history sharpens: he voted against her in 1874 and managed her tour in November 1875.

## Substantive

**S1. The ditch analogue for Tumu's case is geographically impossible** (§A6.7, `D-35`, Sources, OPEN).
- The Mokelumne Hill Canal and Mining Company was organized on 16 November 1852. It drew from the **South Fork** of the Mokelumne and ran through Calaveras County to Mokelumne Hill and Campo Seco (Calaveras County Historical Society). That is the south bank. Tract 301 lies "between the Cosumnes and the Mokelumne" (CR-071 line 230), on the north bank. That ditch could never cross Tumu's homeland.
- *Fix.* Use an Amador-side analogue: a Jackson, Volcano or Sutter Creek ditch drawing from the North Fork or from Dry Creek or the Cosumnes, verified before use. Alternatively, make the case a flume or road on the north bank and drop the named company. Keep `VERIFY` until a source is cited. The date is fine, since Caleb is still with the mounted police in 1852–53, before the patrols of 1854–56.

**S2. The lease rule is confused with the consent rule** (§A6.2, §A6.4, §A6.7; `T-8` Case B).
- `L283` (APPROVED CR-033) already makes every homeland "the nation's own; it can't be sold, and it can be leased only through the Republic" in 1851–52. `L283`'s CR-057 sentence has leases "renewed when the nation consents". `L737` has Fort Hall refusing a sale and leasing instead, "as every later crossing of a homeland does".
- §A6.7 says the lease rule is what "the Upper Mokelumne alone won in 1851" and that it becomes general only by 1873. Under `L283` it was general from the start. What the Upper Mokelumne alone won is the **council's consent bar**.
- The template's 2% royalty on crossings, taken without consent, is a compulsory easement. `T-8` Case B never says how that fits "leased only through the Republic".
- §A6.2 pays the royalty "to the nation's audited account". Elsewhere in the file "nation" means the Native nation, yet Tumu's objection is "the royalty is the Republic's".
- *Fix.*
  - §A6.2: write "to the Republic's audited account" (or say whose account it is).
  - §A6.7: change "every homeland's lease rule" to "every homeland's consent rule" and keep the 1873 side-by-side on that basis.
  - `T-8` Case B: add one sentence saying that under the seventeen templates a registered crossing is a lease the Republic grants on the nation's behalf at the fixed royalty, so `L283`'s "leased only through the Republic" still holds and only the consent is missing.

**S3. A four-for-seven exchange is called "strict parity"** (§A4.3 "No parole": "forcing strict prisoner-for-prisoner parity").
- Vallejo, Salvador, Prudon and Leese (four) are exchanged for seven Bear Flaggers.
- *Fix.* Write "no parole, at Frémont's count": Frémont gets more men and Elias gets no word given. Or keep parity by rank and say so.

**S4. The executive-share hairline is inconsistent, and false as worded in §A5.6** (§A5.6: "before I held any office"; revision-4 note and `D-17`: "before … the Mines office").
- By spring 1848 Elias had been the Carquinez district's elected delegate (`L228`) and the Republic's envoy at Querétaro (`L245`). The claims were entered in spring 1848, after Querétaro, in a "sealed executive registry", which is itself a privilege no private surveyor has.
- *Fix.* Use "before I held the Mines office" everywhere. Have Castro answer with the envoy's commission and the sealed registry; that sharpens his resentment and `CR-109`'s charge.

**S5. The "service clause" is called canon and quietly narrows `L230`'s `[OPEN]`** (§A4.2: "Its transitional clause (`APPROVED`)"; §B `L228`–`L230`; §A11).
- `L230` approves no such clause: it says "exact franchise and naturalization rules remain [OPEN]". The clause is this CR's own `D-22`. §B and §A11 then say the whole naturalization question "passes to CR-109", yet CR-108 itself fixes an immediate civil oath for foreigners who serve in 1846.
- The draft never says who enacted the clause. A clause about service "in 1846" passed on 31 May would come before any fighting; it would have to be a convention article on future service, or an act of the provisional executive after Olompali.
- *Fix.* Write "the founding settlement's transitional clause (`D-22`)" and state the instrument and date. Have §B narrow `L230`'s `[OPEN]` (service route fixed; the rest to CR-109) instead of handing all of it on.

**S6. Quiroz's pledge collides with `L262`** (§A5.4, `D-34`).
- In 1849 Elias "accepts a limited compromise: $2 monthly licenses for residents and $4 for nonresident foreigners" (`L262`). Seasonal Sonorans are the nonresident foreigners. The written pledge "to oppose any punitive tax on Sonoran and Mexican miners" is therefore half-kept in 1849, before the 1850 fight the draft stages. "He will not swear to a republic that would have taxed his cousins": the republic did tax them, at double.
- *Fix.* Make the $4 licence the test. Quiroz reads it as the pledge kept by half, and that, not a hypothetical, is why he will not naturalize. The 1850 demand for $20 is then the fight Elias wins with the paper.
- §A5.4's line that the 1852 sale leaves CR-109 "one fewer witness" reads as Elias buying out a witness. Decide whether that is intended; if it is, the Chronicler should know it.

**S7. The safe-conduct motif skips its middle term** (`D-30`, §A1.1).
- `CT-CALEB` (bible line 193) gives Caleb's standing order of 1862–63: "a chief who comes in under a flag goes home under one". Line 195 makes the January 1863 Mangas Coloradas safe-conduct "anchor the moral code betrayed at the Altai siding in 1921". `D-30` names only 1840 and 1921.
- Caleb was not at the Council House, and §A1 never shows Elias telling him of it.
- Removing the flag from 1840 also makes Caleb's "under a flag" an echo of nothing in 1840.
- *Fix.* Name the 1863 order in `D-30` as the motif's middle term. Plant the transfer (Elias tells Caleb at Tlatelolco, in one line), or say that Caleb's flag is his own dragoon's rule and the two men meet on the principle.

**S8. Paul Kanoa is Victoria's own governor sitting on the Council she opposes** (§A9.2, `D-32`).
- Kanoa was Governor of Kauaʻi from 1847 until **4 January 1877**, a royal appointment. In 1876 the Queen's serving governor sits on the confederal cabinet's usurping Council, and the draft never says what Victoria does. History hands over the answer: his term ends in the first week of 1877.
- *Fix.* Add one line: either Victoria keeps him to keep Kauaʻi quiet, or she lets the governorship lapse in January 1877.
- Also guard against a merge. In September 1873 Victoria dismissed "her schoolmate Judd" (`CT-KAIULANI`, bible line 59; historically Charles H. Judd), and in 1874 she appoints Albert Francis Judd to the bench. §A9.4 should name him as a different Judd, the dismissed man's brother if that holds.

**S9. `D-31`, `D-34` and `D-35` have no integration targets** (§B, §E).
- *Missing in §B:*
  - `L2156` (closing the mother's name);
  - `character_bible.md` `CT-ELIAS` "**Open:** His mother's name" (line 38) and `CT-THORNE-MOTHER` (lines 534, 536, "personal name open");
  - `L740` (the Sonora credit's agent, if Quiroz is to appear there);
  - the finders' bible entries (lines 646–650) for the later lives;
  - `L283` for the ditch case.
- *Missing in §E:*
  - `CT-THORNE-MOTHER` from "Existing people who gain a note";
  - the later lives from the `CT-SONORAN-MINER` and `CT-MIWOK-GUIDE` notes;
  - Paul Kanoa and John Adams Cummins from the list of historical figures without IDs (also Hugh McLeod, Joaquín de la Torre, Mary Maverick if she is cited on the page).
- Also add `L2156` / #1 to "Resolves" or "Narrows".

**S10. Stale markers and counts remain.**
- §B header: "(`D-1`–`D-23` approved; held for author's final read)". All 36 are approved.
- Rows `D-2` to `D-22`: "held for final read".
- `D-9` still states "sixteen treaties" as its decision, with a correction appended. `D-18` reads "the other fifteen (… *seventeen under `T-10`*)".
- §A3.1: "stand as in revision 1" points to a text the file no longer contains (thirty-two delegates, four pillars).
- Row `D-23` sits after `D-30`.
- *Fix.* Restate `D-9` and `D-18` with eighteen and seventeen and note "count corrected by `D-33`". Strip "held for final read". Put `D-23` back in order. State the delegates rule in §A3.1 itself.

**S11. Olompali: Elias's authority and the historicity of Cantúa** (§A4.1, `D-4`, `B2` of review 1).
- Elias, 22, is a civilian delegate and Castro's surveyor (`L218`, `L228`). He "overrules older men" under de la Torre's command (`CR-074 K2`) without any stated commission. The novel's first scene needs that authority on the page: a commission from Castro, or Ynitia's men choosing to follow him.
- The *Hist.* claim that Lt. Manuel Cantúa was "the historical Californio officer killed at Olompali" could not be confirmed. Wikipedia's article and the Marin History Museum name no Californio dead (historically one killed and two wounded, though some accounts say eight). Cite the Bancroft V page, or mark it `VERIFY` and add it to OPEN. It opens the Roll of Deeds, so it must hold.
- "The Bear Flag men who rode out of Sonoma with Vallejo in their hands" reads as if Vallejo were at Olompali. He was at Sutter's Fort from mid-June (§A4.3). Write "who had sent Vallejo to Sutter's Fort".

**S12. Two continuity gaps in 1846** (§A0.6, §A4.2).
- (a) Once the cold open has shown Olompali, the chronological narrative reaches 24 June again after Santa Barbara. Nothing says whether the chapter skips it, retells it from another angle, or cuts straight to Caleb's sling at Monterey. Say which (`T-9` or §A0.6).
- (b) The Chronicler sets Sonoma's Fourth of July beside Caleb's oath. That needs Sonoma still in Bear Flag hands after Olompali drove "Frémont's following back toward Sutter's Fort" (`L232`). Add a garrison or rephrase.

**S13. Soberanes's timeline drops canon's facts** (§A10).
- "the Manila station in 1873, staying in Asian waters through 1876" sits awkwardly with `CR-098 D-17` and G4: he mentors Kiyoshi at Mare Island "from 1872", is still "Kiyoshi's unofficial mentor since 1872" in 1881, and Victoria routes her 1881 request to him.
- §A10 says it grounds `L834`, yet omits `L834`'s central fact: he is Marcus's chief of staff at Vladivostok in February 1878 and brings the squadron home.
- *Fix.* Add "1878: chief of staff at Vladivostok (`L834`)". Say how the mentoring continues from Manila (letters, or Kiyoshi's training cruise).

## Minor

- **M1.** §A1.2 calls the Plutarch "the only thing Elias owns", yet his Missouri clasp-knife pays for the water on the same march. Write "the only thing he owns that he would not sell".
- **M2.** The Minería guard is one of Salazar's men on the Jornada, but "Winter at Santiago Tlatelolco … and the Minería guard" puts him in Mexico City too. Salazar's escort was relieved at Paso del Norte. Place him in one of the two, or say he rides on with Elías González's escort.
- **M3.** Tumu's approximate birth year (1814, `## Fact changes`) appears nowhere in §A5.5. Add it there.
- **M4.** In §A4.3, "In Washington that winter" sits under August 1846 and reads as 1846–47. The court-martial was in the winter of 1847–48; write that.
- **M5.** §A5.4: Walker's men did not "land in Sonora". They landed at La Paz and Ensenada in Baja and crossed into Sonora overland in 1854. Quiroz only "is at Álamos" there; cut the beat (see Literary notes).
- **M6.** §A6.1 and `T-10` place tract 301 "in the north of Mokelumne county". CR-071's table (line 222) puts it across Sacramento, El Dorado and Mokelumne counties.
- **M7.** Sources' Canon line cites "`CR-110` (A1, A3.1; `D-31`)". `D-31` is also this file's Hannah decision; write "`CR-110` D-31".
- **M8.** "Resolves #6" overclaims. `L2161` also lists public royalty receipts and the credit system, which stay `MODEL`, and "royalty share for the school, whose amount stays OPEN" (`CR-034 A17`). This file only narrows that share with a 10% `MODEL` working figure. Move #6 to "Narrows" or name what stays open.
- **M9.** §B for `L283` should list the label changes: `[PROPOSED]` licence commissioners and mounted police become APPROVED by `D-18`, and "Prices, annuity terms … remain [OPEN]" is narrowed by the $0.35–0.50/acre over 25 years (mark it `MODEL`).
- **M10.** §A5.7: "19th-century London sovereign bonds pay … on 1 July and 1 January" overgeneralizes; coupon dates varied by loan. Write "under the convention's terms, coupons fall on 1 January and 1 July (`MODEL`)".
- **M11.** §A1.2: "The expedition's historical split … becomes Caleb's call". McLeod commanded. Make it Caleb's advice, which McLeod takes because the men already have.
- **M12.** §A9.3: Kalanimoku "loses Hawaiian in his own school". He is a Hawaiian-first speaker (`CR-098 D-1`); write "loses Hawaiian as his school's language".
- **M13.** In the §A9.1 table, "Who asks: The cabinet" should read "the confederal cabinet" (`L870`). The row above has "the Queen's ministers", so the bare word is ambiguous.
- **M14.** §A9.2, Kanoa: he was a noble from 1845 and governor from 1847 (Sources has it right; §A9.2 and `D-32` blur it).
- **M15.** `D-31`: Abigail alone calls Elias "Eli" (`L296`), and Hannah of 1 Samuel gives her son to *Eli*. The inverted echo is either a gift or an accident; the rationale should own it.
- **M16.** `CR-110`'s status line still cites "CR-108 (draft, revision 6)".
- **M17.** §A0.1 credits Providencia to Elias alone ("unmistakably Elias's … solo"), while `L216` says he "helps persuade" and §A2.2 has Caleb get him past the pickets. Call it "his win", not "solo".

## Historical spot-checks

| Claim (draft) | Source checked | Result |
|---|---|---|
| Council House: about 65 Comanches, 12 chiefs under Muguara, one captive (Lockhart); 35 Comanches and 7 Texans killed | Wikipedia, "Council House Fight" (citing McLeod's report) | **Confirmed.** The sources conflict on the split of the dead (12 inside and 23 in the streets in the lead; 35 and 29 taken in McLeod). |
| No white flag on entry; the break was of a safe-conduct of talks after the January envoys were told to bring in all captives | Same | **Supported.** The page mentions no flag on entry and says the Comanche met "under an observed truce". In January, three emissaries were told to return captives. Secretary of War A. S. Johnston had ordered hostages taken if all captives were not delivered, so the plan was premeditated, which suits Elias "understanding the plan". Maverick and the McLeod report not read directly. |
| Captives in the camps killed after the fight (`VERIFY`) | Same | **Confirmed:** of 16 captives sought, 13 were tortured to death, Lockhart's six-year-old sister among them; 3 adopted captives were spared; Mrs. Webster escaped on 26 March; 3 were returned on 3 April. The `VERIFY` can close. Elias's "every captive … will die" is a prediction and need not be exact. |
| Salazar shoots stragglers and cuts ears from the dead "to account for his count"; McAllister (Kendall) | Loretta Miles Tollefson's research blog on Salazar (secondary) | **Supported:** McAllister, lame, was shot by a guard near Valencia (about 21 October 1841); Salazar cut ears from two dead men "as proof they hadn't run away" and took three more on the Jornada del Muerto, presenting them at El Paso. The author's check of Kendall vol. I still stands. |
| About 320 men from Kenney's Fort; release 13 June 1842 | Wikiwand, "Texan Santa Fe Expedition" | **Confirmed:** about 320 men, from Kenney's Fort on 19 June 1841; released 13 June 1842. Elías González at El Paso and the surrender sites were not on the page and not checked. |
| Ortiz Old Placers "worked from 1828" | Wikipedia, "Ortiz Mountains" | **Partly.** Wikipedia says the "first significant placer workings began in 1821", the mine opened in 1822 and veins were known by 1832. 1828 is the date conventionally given in Jones (1904) and USGS PP 610, the draft's sources, which were not read. "Worked from 1828" is safe; the author should confirm the PP 610 wording. |
| Lt. Manuel Cantúa, "the historical Californio officer killed at Olompali" | Wikipedia, "Battle of Olómpali"; Marin History Museum; searches | **Not confirmed.** Neither names any Californio dead: Wikipedia gives 1 killed and 2 wounded; Marin History gives "eight (some accounts say only one)". No hit for Cantúa at Olompali. Cite the Bancroft V page or mark `VERIFY` (S11). |
| Paul Kanoa: noble since 1845; Governor of Kauaʻi | Wikipedia, "Paul Kanoa" | **Confirmed:** in the first six lesser chiefs named to the Nobles in 1845; Governor of Kauaʻi 1847 to 4 January 1877; c.1802–1885. |
| John Adams Cummins: noble; Emma's friend; turning to sugar | Wikipedia, "John Adams Cummins" | **Mostly wrong for 1874–76** (B4). Elected representative in 1874; in the Nobles only in 1890 (as minister) and 1892. Voted against Emma in the 1874 election; she asked him to manage her tour in November 1875. Waimānalo became a sugar plantation from 1877 (mill 1881), so "turning to sugar" is acceptable. His mother was a high chiefess. |
| Mokelumne Hill Canal and Mining Company's ditch "of the early 1850s" crossing the homeland | Calaveras County Historical Society, "Mokelumne Hill and Campo Seco Canal" | **Date fine, geography wrong** (S1): organized 16 November 1852, drawing from the South Fork and running through Calaveras (Mokelumne Hill, Campo Seco). It does not reach the north-bank tract. |
| Foreign Miners' Tax, April 1850, $20 a month | Search results (Wikipedia, "Foreign Miners' Tax Act of 1850"; EBSCO; CUNY) | **Consistent** with standard accounts; the pages were not read in full. |
| The 18 treaties; Royce 301 the Cosumnes tract of the treaty of 18 September 1851 | DigiTreaties, Royce cession 302 | **Supported:** cession 302 is dated 18 September 1851, with the Cu-lee, **Loc-lum-ne** (Mokelumne), Wo-pum-ne and Yas-see; 301 is very probably its reserve (not seen directly). A gift for the page: the historical treaty already carries a Mokelumne people's name. |

## Literary notes

- **The hook.** Olompali is the right first scene, but the draft relies on the reader knowing that history went the other way, and few will. Give the page one concrete marker of divergence inside Elias's point of view, without exposition: the Republic's name in someone's mouth, a three-week-old flag, Vallejo spoken of as the Bears' prisoner. The forward flash then lands on a reader who already knows something is different.
- **The flash.** It is the one stated moral line in pages whose own rule is "no scene ends on a stated lesson". Keep it a fact, not a verdict, and drop the claim (§A9.5) that it is also the 1836 mirror (B2).
- **The Council House** works: active, wrong-footed, and left morally open by the "who moved first" sentence. The open question is provenance. In 1840 only the Tejano boy knows who shouted, so how does the Chronicler know? `CR-110` takes great care with the provenance of the boy at Taos, and this scene deserves a source line too (Elias's own account, or the boy grown up).
- **Caleb.** The Llano, the Jornada and "*Elias*" at Paso del Norte earn the bond. The Jornada has one stated lesson too many ("the first time a stranger's choice keeps them alive"); cut it from any prose.
- **Quiroz's later life.** The pledge test and the Sonora credit of 1865–66 earn their place: the contract of 1847 is paid back in kind, and "a business letter" is the right last note. The Walker beat is filler. Making the $4 licence the test (S6) would give him a real grievance and his refusal to naturalize a cause.
- **Tumu's later life.** The ditch case pays off the clause and shows Caleb serving the writ; keep it once it is relocated (S1). Becoming headman about 1856 and the lease of the 1860s are summary. The 1873 side-by-side is good if it compares consent, not leases (S2). His death as the last of the four needs one image to earn the line, for example news of Elias's burial reaching the homeland.
- **The two nobles.** Cummins earns his place, more so with the history: he voted against Emma in 1874 and ran her tour in 1875. Kanoa will earn his only if Victoria has to decide what to do with her own governor (S8). Otherwise he is a name supplied to fill a quota.
- **Over-explanation.** §A4.3 and §A5.6 grade Elias's own wins ("sharpest early diplomatic win", "razor-thin", "lawyerly hairline"). That is acceptable in design notes, but nothing of it should reach the Chronicler's voice, where the reader should do the grading.
