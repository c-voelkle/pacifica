# CR-108 to CR-112 — integration plan (PROPOSED)

**Status:** PROPOSED, 9 December 2026. Written after five fresh-context reviews made that day, one per draft. Nothing here is authorized. Nothing is integrated; `main` is untouched.

**The author's request (9 December 2026, 17:57):** "I think it's a good idea to review all the CRs in turn and come up with a plan for how best to integrate them."

## 1. What the reviews found

| Draft | Review file | Verdict | Blockers | History checked |
|---|---|---|---|---|
| `CR-108` revision 16 (the founding, 1841–48) | `CR-108-review-3.md` | needs fixes first | 3 | 20 of 27 confirmed, 4 not found |
| `CR-110` revision 7 (Parallel Lives) | `CR-110-review-2.md` | not ready as it stands | 3 | 27 of 34 confirmed |
| `CR-109` revision 7 (the American majority, 1848–52) | `CR-109-review-3.md` | needs fixes first; small | 2 | 21 checked, none wrong |
| `CR-111` revision 5 (the gift of power) | `CR-111-review.md` | not ready | 5 | 18 of 21 confirmed |
| `CR-112` revision 3 (the four elders) | `CR-112-review-2.md` | design sound; not yet safe to integrate from | 3 | 24 of 27 confirmed |

No reviewer found a breach of protected intent, a new invented named character, or a hard contradiction with approved canon that the design depends on. The designs stand. What is wrong is of four kinds.

1. **The framing sections lag the bodies.** In all five, `## B` (impact notes), `## E` (ledger and registry), the status blocks and parts of the Decisions tables describe an earlier revision. `CR-108`'s still has Elias turn the riflemen alone; `CR-109`'s stop at revision 5; `CR-112`'s still carry "Pico in the winter of 1886–87".
2. **The drafts have grown into one another.** `CR-108` revision 16 and `CR-111` revision 5 narrate facts that only `CR-112` establishes; `CR-110` hands decisions to a `CR-109` that did not then exist. The serial merge order is circular.
3. **About fifteen canon lines are rewritten by two to four drafts each** (section 3). Three facts are told in three drafts with different words: Castro's refusal of 1847, the rulings of 1852 on the Sobrante and Soscol, and Castro's death.
4. **A handful of real errors and open choices** (sections 2 and 5).

## 2. Errors the reviews found that need no decision

To be corrected in the alignment revisions (stage 1).

- **Against canon.** `CR-111`: never forgetting a name is called Silas's gift, and `L921` makes it his father's; publishing unwelcome results is called Genth's rule, and `L269`/`L272` make it Elias's own. `CR-111`'s registry list uses a retired ID for Victoria. `CR-109`: Elias "silent on the floor" in 1852 against `L292`.
- **Against history.** Sutter joined Micheltorena at Salinas in January 1845, not at Santa Barbara in February. Castro's offer for New Helvetia was November 1845, not spring. Cantúa was an *alférez*. Vallejo's speech for the United States was at a meeting at Larkin's on 27 March 1846 (Miller), which Bancroft doubts took place; it was not the junta of April. The handkerchief dance is misattributed.
- **Between drafts.** "Cahuenga" for February 1845 survives in `CR-108`, `CR-111` and twice in `CR-112`. The staff's rule of examination begins in 1849, 1852 or 1853–55 depending on the draft. June 1856: the regulars answer Elias's call in one section of `CR-111` and move only on Vallejo's order in another. Carson knows the grave in 1847 and is told of it in 1848 (`CR-110`). Gavilan: a night withdrawal in `CR-112`, an hour's reading on the road in `CR-110`. The Mariposa sale of February 1847 has no storyline line, because `CR-110` and `CR-112` each leave it to the other.
- **Stale cross-references** to outline sections, to `Q-`/`R-`/`H-` numbers without a key, and to sections that do not exist.

## 3. Shared canon lines: one owner each

Each line is written once, by the owner, with the other drafts' sentences folded in at the same time.

| Canon lines | Subject | Drafts | Owner |
|---|---|---|---|
| `L216`–`L224` | Arrival, La Brea, Providencia, the font, Sonoma, the table | 108, 110, 112 | `CR-108`; `CR-112` supplies La Brea, the hill, Sonoma |
| `L228` | Gavilan | 110, 112 | written together: `CR-112` below the hill, `CR-110` on the road |
| `L230`–`L232` | The convention; the franchise OPEN | 108, 109, 112 | `CR-108`; `CR-109` closes the OPEN |
| `L236`–`L249` | Standstill, Frémont's exit, the Mariposa sale, Washington and Querétaro | 108, 110, 112 | `CR-108`; `CR-110` writes the sale; `CR-112` its motive |
| `L257`, `L264` | The gold, who is told, Castro refused, the licence | 108, 109, 111, 112 | `CR-108`; `CR-109` the licence |
| `L269`–`L278` | The ingot, the staff's rule, the name, the flood | 109, 111 | `CR-109` |
| `L280`–`L292` | 1850–52: Sutter's titles, the chair declined, the Occupancy Act, the convention, the register, Soscol, Alvarado's seat, the school | 108, 109, 110, 112 | `CR-109`; **the heaviest collision** |
| `L351`–`L358` | The Superintendency, the army, Benicia, Sacramento | 109, 110, 112 | `CR-109`; `CR-112` Benicia and Soscol |
| `L361`, `L390`–`L398` | The panic of 1855, First Minister, the Committee, Honolulu, the Chancellor | 109, 111, 112 | `CR-111`; `CR-112` the cost of 1855 |
| `L385` and §8 | Castro's death | 109, 112 | `CR-112`, once |
| `L479`, `L622`, `L650` | The Protectorship | 112, (110 nearby) | `CR-112` |
| `L872`–`L884` | Puʻuloa, Martina's funeral, the gunboat | 108, 112 | `CR-108`; `CR-112` adds |
| `L993`–`L997` | 1886–87, the burial | 108, 110, 112 | `CR-110` the burial; `CR-112` the crossing and the requiem |

**Ledger quotes that must stay word for word** (or the ledger changes in the same commit): `L282` and `L351` (`C-1852-CONSTITUTION`, `C-1852-SUPERINTENDENT`), `L390` (`C-1855-FIRST-MINISTER`), `L398` (`C-1856-CHANCELLOR`), `L479`/`L622`/`L650` (`C-1861-PROTECTOR`). At these lines sentences are added, never reworded.

## 4. The plan

**One pass, one branch, five register entries.** All five reviewers reached this independently. The CRs keep their numbers, their decisions and their separate entries in `change_requests.json`; the storyline is revised once.

**Stage 0 — the author's decisions** (section 5). Nothing below starts on a point until it is answered.

**Stage 1 — alignment revisions on the draft branches.** In the order 108, 110, 109, 111, 112, each draft gets one revision that:
- corrects the errors of section 2 and its own review's blockers;
- applies the author's answers;
- rebuilds `## B` line by line from its review's table, naming for each shared line the owner from section 3;
- completes `## E`, `## Fact changes` and `## Canon tensions`;
- replaces forward narration of a sibling's facts by a pointer;
- trims what its review marks as residue (`CR-112`: about 200 of 689 lines; `CR-108`: the section on 1848–52 that `CR-109` supersedes).
`CR-110` is rebased so that all five sit on one line of history. A short check of the five against each other closes the stage; a full third round of reviews is not proposed.

**Stage 2 — the integration branch** (`integration/cr-108-112`, from `main`), worked by storyline section, not by CR:
1. §2–§4 (1824–1848): `CR-108` with `CR-110` and `CR-112` folded in.
2. §5–§6 (1848–1852): `CR-109` with `CR-108`, `CR-110`, `CR-112`.
3. §7–§8 (1853–1860): `CR-111` with `CR-109`, `CR-112`.
4. §9–§12 (1861–1868): `CR-112`, `CR-110`.
5. §13–§25 (1869–1902): `CR-108` (Puʻuloa), `CR-110` (Frémont, Sutter, the burial), `CR-112` (1875, 1886–94).
After each block: `sync_master_storyline.py`, `commitments/ledger.py check`, the canon lint. Anchors are re-derived after each block, since every line number moves.

**Stage 3 — everything that is not storyline.**
- `character_bible.md`: one pass per person after all five (Alvarado, Castro, Vallejo, Pío Pico, Caleb, Sutter, Frémont, Carson, Larkin and Elias are each touched by three or more drafts).
- **Design that must not go into the storyline.** `CR-111`'s rules of telling, ladder and friendship arcs, and the scene designs of `CR-108` and `CR-112`, go to `character_bible.md`, `planning/elias_rise_to_power_1844_1861.md` (rebuilt), `planning/part_i_plan.md` and `skills/sierpinski_structure.md`. `AGENTS.md` requires the storyline to read as what happens.
- `historical_background.md`: the *Hist.* material and each divergence, above all Alvarado's death twenty years early.
- `canon_facts.toml` through each CR's fact changes: the deaths (Castro, Alvarado, Vallejo, the Picos, Carson, Sutter, Frémont, Jessie), the dates five drafts lean on (18 May and 2 August 1846, 31 May 1851, February 1851), and a guard so that Alvarado's death is not later "corrected".
- Ledger: the amendments each review lists. Registry: notes, and Jessie Frémont as the one new person.
- `change_requests.json`, coverage comments, the `AGENTS.md` canon paragraphs, `CR-107`'s grid.

**Stage 4 — check and hand over.** `preflight.py --integration`; one fresh-context review of the integrated storyline against the five CRs (the test is whether a reader of the storyline alone gets the approved story, and whether any ledger quote or protected intent moved); a pull request for the author. Merging to `main` is the author's.

**Size.** The reviews estimate about 35, 18, 20, 9 and 25 storyline passages for the five. Allowing for the shared lines that is some 80 passages and 5,000–7,000 words of synopsis, a dozen ledger edits, some forty character notes, and the planning documents. It is the largest integration since the Civil War set.

## 5. Decisions needed before stage 1

Recommendations are the drafter's.

| # | Question | Recommendation |
|---|---|---|
| I-1 | **One pass on one branch,** as above, in place of five serial integrations? | Yes |
| I-2 | **Castro's refusal** is dated October 1847 in all five drafts, but its dialogue cites the Mines office, the sealed registry and Querétaro, all later. Keep the date and rewrite the exchange in the future tense, moving Castro's two retorts to his testimony of 1851–52; or move the scene to late 1848? | Keep October 1847 and rewrite the words |
| I-3 | **Who is a "resident" for the $2 licence** (`CR-109`)? Six months' registered residence, or a declaration of intent to become a citizen. Under the first a Chinese or Sonoran miner of six months pays $2; under the second most Chinese pay $4 | The author's call; it decides what the Chinese pay and the labour argument of 1852–53 |
| I-4 | **`CR-109`'s sixteen decisions still marked PROPOSED** (`D-1`, `D-3`–`D-6`, `D-8`–`D-16`, `D-21`), on which approved ones rest, and the strategy review's open points (`ST-1`, `ST-2`, `ST-4`–`ST-8`): approve, or go through them first? | Go through them in one short round; the reviewer sees none as risky |
| I-5 | **The rulings of 1852** are told in three drafts. One sentence, owned by `CR-112`: the register voids the Sobrante and Soscol on the same ground, confirms Las Mariposas, and an act settles Soscol? And is the Soscol act a ledger entry? | Yes; a ledger entry, since it conveys Benicia and the arsenal ground to the Republic |
| I-6 | **Frémont's railroad, 1866–73** (`CR-110`): the historical Memphis–El Paso company cannot exist as drawn, since Texas and El Paso are Confederate and the southern connection is Richmond's | Needs a redesign in `CR-110`; I would bring two options |
| I-7 | **What Las Mariposas pays Frémont** (`CR-110`): several passages give him a fortune, against the rule that the gold is the Republic's and only citizens register lodes | He holds the surface and its rents; the grievance is that the lodes under his own land are other men's. To confirm |
| I-8 | **The Chronicler's Solon essay** (`CR-110` `D-24`): move from 1855–56, where it now sits in the year of the ruin and beside `CR-111`'s essay, to 1867, after the speech of 1861 and Vallejo's leaving? | Yes |
| I-9 | **Alvarado's death is over-determined** (`CR-112`, second review): four causes, and three devices for Elias's absence. Cut the flood's delay and "a day late", keeping the forbidden message: he forbids sending for Elias, nobody sends, and Elias learns of the death from the gazette? And drop "the Republic kills him"? | Yes to both; it is harder on Elias and simpler |
| I-10 | **The letter of 1861 and Honolulu.** Approved `CR-068` has Elias sail to Honolulu in May 1863 to ask in person. May the letter be what the reader recognises there, without the book saying so? | Yes, unsaid |
| I-11 | **The crossing of 1886** (`CR-112` `D-33`): canon has Noe as his physician and bearing Julian that year. Who advises against the crossing, and who presides at Santa Barbara on 31 May 1886 (the President of California in 1886 is OPEN)? | A named decision is needed; I would bring a proposal with the canon lines |
| I-12 | **Vallejo's trade** fails the premise as worded: he does not lose "being right in public" *to Elias*. Reword as: he keeps his land and office and gives Elias the legality he never believed in? | Yes |
| I-13 | **Where `CR-111`'s rules go.** Its rules of telling, ladder and arcs into the character bible and the planning and structure documents, and only its third movement (1853–56) into the storyline? | Yes |
| I-14 | **June 1856:** if Vallejo "does not hesitate", why do the regulars sit for five weeks until Elias lands (`CR-111`)? | Needs one reason on the page; I would bring a proposal |

Smaller open items listed in the reviews (Cantúa's rank, the flume analogue, Jessie's house, Elias's answer of 1848, who buys Las Mariposas at auction, whether Maxwell and Martina are registered, the gunboat's year) can stay OPEN through integration if their markers are narrowed and not removed.

## 6. The author's answer (9 December 2026, 18:44) and the proposals on the open points

> "I agree with all of your recommendations, and I would say let's go forward as proposed. Do you want to go through the open points first and give me your proposals?"

**APPROVED by that message:** the plan of section 4 and `I-1`, `I-2`, `I-5`, `I-7`, `I-8`, `I-9`, `I-10`, `I-12`, `I-13` as recommended, and the round through `CR-109`'s open decisions (`I-4`). **Still open:** `I-3`, `I-6`, `I-11`, `I-14` and the content of `I-4`, for which proposals follow. All are PROPOSED.

| # | Point | Proposal |
|---|---|---|
| P-1 | **`I-3`: who is a resident for the licence** | **The licence follows residence; the vote follows the declaration.** A man registered six months pays $2 whatever his flag, and whether or not he has declared. The seasonal man and the newcomer pay $4. It is `CR-109`'s own principle, one book for every flag, and canon's words ("residents", "nonresident foreigners") bear it. Consequences: a Chinese or Sonoran miner of six months pays $2; the camps' $20 bill of 1850 and the bill of 1853 become attempts to take that away, which the Republic refuses twice; the sentence that most Chinese "pay the nonresident licence" goes. What the Chinese lack is the date of the vote, and that stays the open question for the later CR (`ST-8`) |
| P-2 | **`I-4`: `CR-109`'s sixteen decisions** | Approve `D-1`, `D-3`–`D-6`, `D-8`–`D-16` and `D-21` as drafted, with `D-4` amended by `P-1` and the amendments `P-3`–`P-9`. Figures stay `MODEL` |
| P-3 | `ST-1`: the amnesty of 1852 gives the Committee's men the city and asks nothing | **Price it.** The merchants get their paid police, court and jail. The Committee's companies disband or muster into the militia under commissioned officers and hand in their rolls. The customs house, the Assay Office and mint and the harbour get a **revenue guard** of the Republic under the Superintendency, the first unit Marcus Vance drills. It is a new institution and a line in the ledger. It is also why, in 1856, the Committee can hold the city and cannot touch the money (`P-13`) |
| P-4 | `ST-2`: the other side never makes its best offer | The $20 bill is named as the accession men's programme, mine free and tax the foreigner, and its defeat is the first defeat of accession. The accession men, not Washington, float the assumption of the London debt on the Texas model; the bondholders' agent, who protests every quarter, declines to back them because every coupon has been paid on the day |
| P-5 | `ST-5`: the wins are bought from a windfall | A registered claim can be sold, mortgaged and inherited from 1849; that is what a page buys that a camp's custom does not. One sentence names the settlement of 1853–56 as what the wins of 1849–52 bought time for |
| P-6 | `ST-4`: the bookkeeper has a position | He lays his own register pages and royalty receipts before the Assembly before the charge is brought, as he lodged the pledge of 1849 in the gazette. Not the alternative (his claims in trust while he holds the office): it would bind later canon on his fortune that this round has not read |
| P-7 | `ST-6`, `ST-7`, `ST-8` | One sentence each, as the strategy review proposed: the Council of State of 1852 is his answer to the summer of 1851 and in 1856 proves not enough; each group is marked bought or bound, and the two bought ones, merchants and Broderick's men, are the two that fight in 1856; the Chinese are taxed with a receipt and without a date |
| P-8 | Elias at the convention of 1852 (`CR-109` against `L292`) | He is not a delegate. He is heard as Director of Mines on the mining articles and the school, where canon has him read the Ordinances and propose, and is silent on everything else. "Silent on the floor" becomes "speaks to his own articles and no others" |
| P-9 | When the staff's rule begins; the gazette; the sergeant; the fire engines | Examination begins in the Assay Office in 1849, is extended to the whole Superintendency by the constitution of 1852, and reaches the general staff in 1855; the three drafts then agree. The quarterly Mines gazette of 1849 becomes the Republic's weekly gazette in 1852, which prints register entries and protests. The sergeant of 1849 applies to be a licence station's weigher and fails reading and reckoning, not assaying. The Republic pays fire companies by the fire attended and buys no engine |
| P-10 | **`I-6`: Frémont's railroad, 1866–73.** Two options | **Option A (recommended): a Union road to the Republic's frontier.** *Hist.*: in 1866 he bought a Pacific railroad in Missouri and lost it (`VERIFY` the particulars), before the Memphis and El Paso. In the Republic's world his company builds west from Missouri through Union Kansas toward Raton, wholly in the Union, as a Union general's would. He applies to the register for the connection across New Mexico to the Pacific. The register offers running rights over the Republic's own line and keeps the right of way. His Paris agents print the application as a grant. In July 1870 Grant attacks, the Republic closes its ports and its frontier to the Union, and the road ends at a closed border; the Paris court reads the register's one published line in 1873. He stays a Union man throughout (`CR-110` `D-33`). **Option B: a dead charter.** French promoters buy up a pre-war Texas charter and put his name on the prospectus; he never builds. It keeps history's company and makes him smaller than the book wants |
| P-11 | **`I-11`: the crossing of 1886** | He crosses in May on a ship of the navy with a naval surgeon, against Noe's advice. Noe, his physician, is carrying Julian and does not come; the book need not date the birth beyond canon's year. Caleb meets him at Santa Barbara, where both stood in 1846. Vallejo, the senior surviving signer and seventeen years President, presides on the platform; the sitting President of California attends and is not named, so that office stays OPEN for 1867–86. "Fourteen months off" becomes "both know what he intends". The crossing is recorded as a fact, so that no later CR places him on Oʻahu in those weeks |
| P-12 | `I-9`, as approved, in its final form | Alvarado forbids sending for Elias; nobody sends; Elias reads of the death in the gazette at Monterey and comes for the burial. Martina's funeral in 1875 keeps its weight: she never tells him who forbade it. "The Republic kills him" is dropped |
| P-13 | **`I-14`: June 1856, the five weeks** | **Vallejo acts on the first day and does not go in.** He orders the regulars to hold Benicia, Mare Island and, with the revenue guard, the customs house and the mint. They do. It is Castro's advice, and it is the advice a boy gave him at Gavilan ten years before: hold the water and the guns, and let them come down. Sherman, for the militia, can get no arms and resigns (*Hist.*). So for five weeks the Committee has the streets and the Republic has the money, and neither President nor general will send the conscripts of 1855 into a city of six thousand armed citizens without a civil force beside them. Only Elias can raise that. He lands, the citizens come at his call, and the President gives the order. It keeps the author's decision that the regulars move only on Vallejo's word, and it fills the OPEN item on Castro's part |
| P-14 | Small items the reviews leave open | Cantúa is an *alférez*. Vallejo's argument for the United States is dated to the meeting at Larkin's of 27 March 1846 (Miller; Bancroft doubts it), and the library scene of November 1845 says only that he already held the view. Vallejo "signs last" becomes a decision of `CR-112`. Jessie's house, Elias's answer of 1848, the buyer of Las Mariposas at auction, the gunboat's year, and whether Maxwell and Martina Castro are registered stay OPEN, narrowed |

## 7. The author's answer (9 December 2026, 19:04)

> "I approve all as suggested, including option b for fremont, just for simplicity's sake. Please proceed with the alignment revisions"

**APPROVED:** `P-1`–`P-14`, with `P-10` decided as **Option B** (the dead charter: French promoters buy up a pre-war Texas charter and put Frémont's name on the prospectus; he never builds). Stage 1 is authorized. Stages 2–4 follow the plan; the merge to `main` remains the author's.

## 8. Stage 1 done (9 December 2026)

| Draft | Revision | Branch | Preflight |
|---|---|---|---|
| `CR-108` | 17 | `draft/cr-108` | 0 errors |
| `CR-110` | 8 | `draft/cr-110` (now contains `draft/cr-108`) | 0 errors |
| `CR-109` | 8 | `draft/cr-109` (contains 108 and 110) | 0 errors |
| `CR-111` | 6 | `draft/cr-111` (contains 108, 110, 109) | 0 errors |
| `CR-112` | 4 | `draft/cr-112` (contains all five) | 0 errors |

The five drafts sit on one line of history, and `draft/cr-112` holds all of them. Each has its review's blockers applied, its impact notes rebuilt line by line with one owner per shared storyline line, and its ledger, registry, tension and fact sections completed. Every decision in all five is approved.

**Not done in stage 1, and carried into stage 2:**
- `CR-112` is not trimmed (its review would cut about 200 lines); the history blocks and scene commentary move out at integration.
- The workbook checks for 1849–52 (`CR-109` `## D`): the outlays against the surplus after the coupon, the Sacramento buy-out, the revenue guard.
- The short cross-check of the five against each other, which the plan puts at the end of stage 1, is still to run.
- Items marked `VERIFY` or OPEN in the drafts stay so; none blocks the pass.

## 9. Verification pass and cross-check of the five (9 December 2026, 19:21)

> "Please try to verify the remaining unverified claims and then proceed to cross check the five against each other."

**Now at:** `CR-108` revision 18, `CR-110` revision 9, `CR-109` revision 9, `CR-111` revision 7, `CR-112` revision 5. All pass `preflight.py --draft` with 0 errors. `draft/cr-112` holds all five.

### Verification

| Claim | Draft | Result |
|---|---|---|
| Gold dust at $16 an ounce in San Francisco, $18 or more in the East | `CR-109` | Confirmed (the merchants' valuation of September 1848; assays about $17.90–$18.20) |
| The Union leased its lead mines and would not sell them | `CR-109` | Confirmed: 1807 to 1846, in Missouri and then Illinois and Wisconsin |
| Washington assumed $10 million of Texas's debt in 1850 | `CR-109` | Confirmed |
| Lincoln to Jessie Frémont, "quite a female politician"; Hay's diary gives his side | `CR-110` | Confirmed (the diary entry is of 9 December 1863) |
| Lincoln's reply "Now, at once" | `CR-110` | Not confirmed in the source read; the draft now says only that he told her to come at once |
| Frémont's father a royalist émigré | `CR-110` | Corrected: by the recent biography a French Canadian from Quebec; a royalist émigré only in older accounts. The essay no longer leans on his politics |
| The Western Department of July 1861 reached New Mexico | `CR-110` | Confirmed by the review of revision 7 |
| Carson trapped with Gantt | `CR-112` | Confirmed (Peters's life of Carson: he joins "Gaunt's party" and winters on the Arkansas) |
| 1844 a dry year | `CR-112` | Confirmed (1843–44 a recorded drought; Frémont's report on March 1844) |
| How news of Houston's inauguration reached the Santa Fe prisoners | `CR-108` | No source found; marked as the CR's own |
| A north-bank flume company on the Mokelumne, 1852–53 | `CR-108` | No analogue found; the company stays unnamed and invented |
| The *cascarón* at a dance of mid-1845 | `CR-108` | Not checked in a source; marked as general knowledge and a small liberty with the season |

**Still unverified, none blocking:** Lucien Maxwell's literacy (`CR-110`); how Andrés Pico died, beyond one web source; whether Hartnell translated the proclamation of November 1844; who attended Martina Castro's funeral; where Vallejo was in 1865 in history (`CR-112`).

### Cross-check

Method: a script checked every reference from one draft to another's decisions, tensions and sections (all resolve), and searches followed some forty shared facts through the five files.

**Disagreements found and removed.**
- `CR-110` still spoke of "the two rulings of 1852" in a set piece and in `D-38`, and still placed the Solon essay at 1855–56 in its design list and in `D-24`. Both now follow `D-45` and `D-46`.
- `CR-108`'s source note still had Sutter join Micheltorena at Santa Barbara in February 1845, and its list of unregistered names still made Cantúa a lieutenant. `CR-108` did not yet say that Vallejo signs last, which `CR-112` `D-49` assigns to it.
- `CR-109` called Broderick the Republic's "first friend" against `CR-111`'s rule that Elias makes no friend at home who is not also something else; had Vallejo bring "the letter and nothing else" against `CR-110`'s marked newspaper; did not keep Hock Farm back from the sale of 1852, where `CR-110` has Sutter die; cited the wrong section for Castro's end; and had Elias "at sea" through the summer of 1851 in its decision table.
- `CR-111` `D-1` dated the staff's rules to 1853–55 against its own rule 6 and `CR-109` `D-45` (in stages from 1849).
- `CR-112` still described `CR-110`'s Solon as one who "lives to see" his kinsman govern.

**Checked and found in agreement:** Providencia and Cahuenga; Caleb on the eve; Castro's refusal in October 1847 and his testimony of 1851–52; the licence by residence; the gazette (quarterly from 1849, weekly from 1852); the revenue guard in 1852 and 1856; Alvarado's seat, ruin, speech and death; Castro's death; Sonoma before the 1836 table; Gavilan below the hill and at first light; the Mariposa sale of 10 February 1847 and what it pays; the rulings of 1852 and the Soscol act; June 1856; the crossing of 1886; the essays' placement.

**Left as they are.** Castro is "thirty-six" in November 1844 on a birth of about 1808, where Bancroft has about 1810; the draft says so. `CR-112` is still untrimmed.

Stage 1 is complete. Stage 2 has not started.

## 10. Stage 2, step 0: the workbook check (9 December 2026, 19:55)

> "It's time to proceed with stage 2 of the Integration plan for crs 108 through 112. Please do the workbook check first and report back on what these crs would change."

**Method.** Candidate Events rows were added to scratch copies of `finance/Pacifica_financial_model_1846-1932.xlsx` and recalculated in LibreOffice, Story and Stress. The unchanged copy reproduces the saved values exactly. The workbook in the repo is not changed. All amounts are `MODEL` working figures.

**Working rows tested.**

| Row | Years | $m | Basis |
|---|---|---|---|
| Castro's soldiers' arrears (`CR-109` `D-21`) | 1849 | 0.08 | About 200 men, eighteen months, plus officers. The winter's royalties (E114's $0.11m for Oct–Dec 1848, then Jan–Mar 1849) cover it |
| Counties' half of the licences (`CR-109` `D-4`) | 1849; 1850 on | −0.125; −0.5 a year | Half of E92's flat $1m |
| War-damages act of 1849 (`CR-109` `D-10`) | 1850–52 | 0.1 a year | *Hist.* scale: the U.S. board on the California Battalion's claims had $865,803 presented and about $130,000 allowed when it reported |
| San Francisco police grant and stone jail (`CR-109` `D-13`) | 1852–56; 1852 | 0.05 a year; 0.05 | The Republic's share |
| Revenue guard (`CR-109` `D-39`) | 1852 on | 0.084 a year | 120 men tested as extra to the army path |
| Sacramento buy-out, including Sutter's remaining lots (`CR-109` `D-11`) | 1852; 1853–57 | 0.4 out; 0.09 a year back | Instalments over five years |
| Capitalized London coupons (`CR-108` `D-7`, `B3`) | 1848; 1849 | +0.888 principal; +0.47 cash | 1 July 1848 and 1 January 1849 coupons are rolled into principal, so 1849 pays only the July coupon in cash. The workbook charges no 1848 interest but adds nothing to principal, and it charges all of 1849 |

**Results (Story).** London is counted as clear in the first year the total debt is no more than the Republic's own bonds issued to date.

| | Balance 1849 / 50 / 51 / 52 | New bonds 1849 / 50 / 51 / 52 | Debt end-1859 | London clear |
|---|---|---|---|---|
| Workbook now | 0.33 / 0.27 / 1.42 / 1.18 | 1.40 / 0.34 / 0 / 0.04 | 1.12 | 1858 |
| All rows as extra money | 0.54 / **−0.38** / 0.74 / **−0.12** | 1.29 / 0.81 / 0.32 / 1.49 | 6.05 | **1863** (1866 if the counties' half runs on) |
| **Proposed** (counties' half earmarked, guard inside the army path) | 0.67 / 0.13 / 1.27 / 0.53 | 1.20 / 0.38 / 0 / 0.76 | 2.96 | **1859** |

In every variant the Story case has 0 failed checks and the Stress case 51. Residents and GDP are unchanged, and the Story debt in 1887 and 1932 is unchanged.

**Finding.** If the counties' half of the licences is new spending, `CR-109` overruns the surplus after the coupon in 1850 and 1852. The overrun pushes the London repayment past 1859 (`L383`) and into the war, against `CR-068`'s decision to clear London first. The other outlays fit. The counties' half is about $1.6m of the $2.6m that `CR-109` adds over 1849–52.

**Proposals (PROPOSED, for the author).**
- `W-1` **The counties' half is earmarked, not added.** It is spent in the mining counties on the courts, recorders and roads that the Budget's civil-services and works lines already carry ($1.7m and $1.2m in 1850), and it is published quarterly. The bondholders' agent protests the earmark because it binds money that would otherwise retire debt. There is no Events row and no new money. Alternatives: (B) treat it as extra money and amend `L383`; (C) reduce the share or move its start to 1851, which amends `D-4`.
- `W-2` **The revenue guard is drawn from the army path,** which grows from 2,200 to 3,000 men in 1852. There is no row.
- `W-3` **Stage 2 adds these Events rows:** the arrears, the war damages, the police grant and jail, the Sacramento buy-out and instalments, and `CR-108`'s capitalization (a Debt-assumed row and the 1849 cash correction). The amounts are those above, `MODEL`, under one master lever that reproduces the current workbook exactly at 0.
- `W-4` `CR-110`, `CR-111` and `CR-112` change nothing in the workbook:
  - the Soscol act conveys land without cash, and the workbook buys no Mare Island;
  - Frémont's escrow is private rent;
  - June 1856 falls inside the 1856 army path;
  - `CR-108`'s 10% royalty share for Carquinez falls inside Technical programmes.
- E92 (licences) stays flat at $1m and is not rebuilt from miner counts. Plan `P-1` (licence by residence) moves it by less than its own uncertainty.

`D-4`, `D-11`, `D-21` and `D-39` hold under `W-1`–`W-3`.

## 11. The author's answer (9 December 2026, 19:47) and the workbook built

> "W1-w4 make sense to me and are approved. Please make the suggested changes and then hold before Integration"

**APPROVED:** `W-1`–`W-4`. **Done:**
- Events E266–E273 are in `finance/Pacifica_financial_model_1846-1932.xlsx`, built by `finance/build/cr108_112_founding.py` under the master lever `fy_on`; `fy_on` 0 reproduces the previous workbook exactly. Results are in `finance/CR-108-112-workbook.md`.
- The budget stays in surplus after the coupon in 1849–52, London is clear in 1859, and the failed checks are unchanged at Story 0 and Stress 51.
- `CR-109` revision 10 records `D-47` and amends A1.3, `D-4`, `D-39`, `## D` and the ledger note.
- `CR-108` revision 19 records `## D`.
- Both pass `preflight.py --draft` with 0 errors and 0 warnings.

**On hold, at the author's instruction:** stage 2 (the integration branch, `integration/cr-108-112`) has not started. `AGENTS.md`'s workbook paragraph is updated at integration (stage 3).

## 12. Author's corrections during block 1

- **9 December 2026, 20:43 and 20:51:** order-and-flow pass over block 1.
- **20:59:** at the Llano Elias learns from Caleb how to move tired and frightened men; he already learned at Independence that being right is not enough.
- **10 December 2026, 07:43:** "Caleb doesnt play any role in the Castro meeting. Maybe it makes more sense for him to stay with Sutter, whim he likes, and that's how he gets to know the riflemen?" **Applied:**
  - Caleb takes the place among Sutter's riflemen that Elias declines and winters at the fort, promised a league like the rest.
  - Elias rides alone to Monterey and to La Brea.
  - At Providencia Elias crosses the pickets to Caleb's fires, and Caleb asks the riflemen what they are fighting for. He rides off the field with them and gives up his league with theirs.
  - Caleb, still in Sutter's service, tells Sutter who spoke for him.
  - Caleb leaves Sutter to build the Carquinez boatyard with Elias.

  This amends `CR-108` A2 and `CR-112` A3, where Caleb rides to La Brea and crosses the pickets with Elias.
- **10 December 2026, 10:20 (fifteen remarks on block 1; "The Proposed items from that section can all be considered approved").** The PROPOSED labels in §1–§4 (18) are now APPROVED, and so are the ledger entries C-1847-CAHUENGA, C-1848-GUADALUPE, C-1848-BV, C-1848-BV-COMMERCE, C-1848-SAUSALITO and C-1848-UK-DECLARATION. **Applied:**
  - (1) The riflemen's leagues come under Micheltorena's general title of 22 December 1844. The Sobrante is Sutter's own price, granted on the march in February 1845; Elias reads it among Sutter's papers.
  - (2, 3) Frémont: the news in December 1845; the meeting at Monterey in late January 1846, where Elias interprets for Castro and Castro grants leave to winter in the San Joaquin; the camp at Hartnell's Alisal early in March; Castro's order of 5 March; Gavilan on the 6th.
  - (4) Solano is introduced at first mention: Sem-Yeto, the Patwin chief who has been Vallejo's ally since 1835.
  - (5) Sonoma, 14 June 1846: Arce's horses taken on 10 June, the Casa Grande, the brandy and the capitulation, and Salvador Vallejo, Prudon and Leese.
  - (8, 9) San Pasqual, Cahuenga, Frémont's road out with the Mariposa sale, the Mormon Battalion and Carquinez, Taos, Washington, and the court-martial, in that order. Marshall is placed with Frémont's departure.
  - (10) Frémont's later dealings are named: 1849, with the Mariposa deed; 1856, as candidate.
  - (12) Three missions.
  - (13) Larkin, Benton, Jessie Frémont, Kearny, Andrés Pico, Gillespie and Bandini are introduced at first mention.
  - (14) Vallejo sailed by Panama in the early summer of 1847, before the October find, and Elias does not write the secret to him. The pardon of 1848 is asked for that silence. This narrows `CR-109`'s pardon.
  - (15) The Tromelin paragraph moves from §4 to §6, told by Lot on the ride of autumn 1849, as an argument for the partnership.

  **Proposed, awaiting the author:** (6) Ynitia's first meeting and his reasons; (7) whether Elias kills at Olompali; (11) the Taos rising and the Republic.
- **10 December 2026, 10:45:** "Yes I approve the three proposals." **Applied:**
  - (6) Elias meets Ynitia at Sonoma on 6 November 1845 among Vallejo's allies, and tells him that a grant is as good as the government behind it. On 23 June 1846 Elias rides ahead of the lancers to Ynitia's adobe, and Ynitia decides that night, for three reasons: Vallejo's capture, Solano's compact and the founding settlement's guarantee of his title.
  - (7) At Olompali Elias shoots one of the four Bear Flag dead at a few paces. It is his first kill and the only man he ever kills with his own hand. He never speaks of it, and Caleb saw it. The man's name is OPEN.
  - (11) The Taos rising is for Mexico, against the American occupation. Its leaders know California's news, and the occupiers read California into the rising. Whether the Republic's example helped to hang the Colonel stays as unproven as the letter.

## 13. Block 2 (§5–§6, 1848–1852), written 10 December 2026

§5 is rebuilt in chronological order and every addition is labelled APPROVED under the CR that carries it. The canon sentences and all ledger-quoted sentences are kept word for word, with their labels in place, and new labelled text comes after them.

- **CR-108:**
  - the deed paragraph (Upper Big Bar, Quiroz's two terms, Tumu's condition, the Carquinez deed, Castro refused by the executive rule, the sealed registry, Sutter learning in October);
  - Sutter's Fort as the northern licence station;
  - the Occupancy Act (shared with CR-109);
  - the Treaty of the Upper Mokelumne and the council's leave, with Caleb's mounted police from 1851;
  - the register of 1852 (New Helvetia confirmed, the Sobrante void, Sutter paid at Sacramento).
  - The old "[PROPOSED] Licence commissioners…" sentence is relabelled APPROVED — CR-108; it carries no ledger quote.
- **CR-109:**
  - landing paper and claim book;
  - the Naturalization Act 1849;
  - licence by residence, Quiroz's "pledge kept by half", the earmarked counties' half (W-1);
  - first coupon and the pledge of claims, Castro's arrears, the war-damages act;
  - the stamped ingot, the examination, the Olompali sergeant, *el Ensayador*;
  - the gazette;
  - the flood of January 1850;
  - the $20 defeated and Sonora 1850;
  - the chair declined and Vallejo asked second;
  - the oath of 31 May 1851 (Marcus Vance introduced);
  - the Committee of 1851 and the price of the amnesty (the revenue guard per W-2);
  - the charge answered in 1851–52, Quiroz selling his quarter;
  - the convention and ratification of 1852.
- **CR-110:**
  - Taos, January 1849;
  - Frémont's entry by the Gila;
  - Las Mariposas confirmed in 1852 as surface only.
- **CR-112:**
  - Pico after 1850, the south's patron;
  - Alvarado's Council seat;
  - Soscol void, then settled by act.
- The courts [OPEN] is narrowed to statutes and jurisdictions (claim procedures are now the Mining Law's).
- In §6, the Honolulu visit and Abigail's parting are dated June 1851, so that Elias is away for the Committee.
- Left for block 3:
  - the army lines of §8;
  - the 1852 Council's composition beyond Alvarado's seat.

Preflight: 7 of 7 pass. Held for the author's reading before block 3.

## 14. Author's notes on block 2 (10 December 2026, 17:51)

Eleven remarks.

**Applied now:**

- **7:** the bondholders' agent objects once, in writing, to the earmark; the other two protests are cut.
- **8:** the rivermen bet pinches of dust on whether the Director can tell each man which roof he came off. At the oath nobody bets against him.
- **11:**
  - The Abigail paragraph is relabelled APPROVED — CR-022, CR-109.
  - The §6 Honolulu sentence goes back to the canon "In 1851".

**Approved without change:**

- **9:** the Soscol settlement.
- **10:** the delegate who moves the Superintendency article.

**Proposed to the author, held for his answer:**

- **1:** the examination rule's author: Frederick D. Kohler, the historical New York jeweller and assayer who came out with Broderick in 1849, as chief assayer and later the Republic's first examiner.
- **2:** the Sonorans' earlier man: Juan Bautista de Anza.
- **3 and 11:** Abigail's season, from autumn 1849 to June 1851, told in §5. The CR-022 paragraph moves there and is split at its dates.
- **4:** the charge moves to the spring 1850 session, straight after the $20 fight. Caleb's testimony is cut. Castro answers one question. The hairline is answered by the pages printed in Elias's own name. This amends `CR-109` D-15 and `CR-108` §A5.6 in stage 3.
- **5:**
  - The "public government cannot coexist with private courts" sentence closes the Committee paragraph.
  - The Superintendency gets its own case: the gold is a wasting asset, and one office must turn it into a country before it runs out.
  - The [OPEN] on incorporation and patents is closed from `CR-108` §A8: the General Incorporation Act and the Patent Statute of 1852.
- **6:** Frémont's fame rests on his Report, the overland companies' road book. The closing line is reworded.

### 14.1 Proposals approved (10 December 2026, 18:26) and applied

- **1:** Frederick Kohler is the chief assayer from the summer of 1849, comes out with Broderick, writes the examination, becomes the first examiner in 1852 and dies in 1864.
- **2:** "another Anza".
- **3 and 11:** the CR-022 paragraph leaves §6 and is split across §5:
  - autumn 1849: the gazette and the office;
  - the flood: the matched lists;
  - October 1850: the cholera, then the winter and spring as lovers;
  - the oath, where Abigail keeps the mission's tables and takes no oath;
  - June to August 1851: Pruett's proposal and the wedding.
- **Pruett, made explicit (author's direction):**
  - Caleb's messmate on the Jornada and at Tlatelolco, shipped home by Veracruz in 1842.
  - Brought out by Caleb's letter of 1848, by the Gila road in the spring of 1849.
  - A teamster who boards at the mission and files no first paper.
  - Elias knows him as Caleb's friend.
  - Abigail tells him the truth before she answers; he asks again and never speaks of it.
  - Caleb keeps it from Elias.
  - This motivates the watch of 1863 and makes Mesilla 1862 harder.
- **4:** the charge moves to spring 1850, after the $20.
  - Three-part answer, and Castro answers one question.
  - Caleb's testimony cut; Quiroz's sale moves to the 1852 register.
  - "never quite erased", with 1856 named rather than "never leaves the pamphlets".
- **5:**
  - The canon private-courts sentence opens the remedies of winter 1851–52.
  - Elias's case for the Superintendency: the gold as a wasting asset, one office from claim book to works, printing its accounts.
  - The [OPEN] on incorporation and patents is closed with the General Incorporation Act, the Patent Statute of 1852 and the trades of the assisted passages.
- **6:** "Many Americans in California stay foreigners; the most famous of them is the man whose Report the overland companies carried west."

**Stage 3 follow-ups:**

- `CR-109` D-15 and A3.4: the charge's date and content.
- `CR-108` §A5.6: "four years later, under oath" becomes the spring of 1850, one question.
- Character bible:
  - `CT-PASTOR-DAUGHTER`;
  - Pruett: register `CT-HENRY-PRUETT` if not present;
  - `CT-CASTRO`;
  - Kohler: new `CT-FREDERICK-KOHLER`, historical.
- `CR-022`'s "Only Caleb knows" is amended: Pruett knows too.

### 14.2 Abigail is not a work relationship (author, 10 December 2026, 18:45)

Hisa is already the working partnership. Abigail stands for the retreat into private life, the womb, not public duty: with her Elias is not a hero, just a regular good man.

Changes to §5:
- **The first meeting:** a note to his lodging, then Sunday suppers at the mission house. She doesn't go to his office, reads no gazette after the first number and asks nothing about the gold.
- **The flood:** she keeps the mission's kitchen, takes him out of the boat line on the third night, calls him a fool and makes him sleep. The matched lists are cut.
- **The winter of 1850–51:** he carries her water, loses at checkers, sleeps in her father's chair and is scolded for his boots.
- **The departure:** he leaves the one house where he was nobody's Director.

All the other changes in §14.1 are approved. In stage 3, carry this into `CT-PASTOR-DAUGHTER` as her role in the design.

### 14.3 Abigail and the Republic want the same man (author, 10 December 2026, 19:00)

This corrects §14.2. Abigail and the Republic are two parties that want the same thing, which only one can have. She wants a simple, normal life with him. Giving it to her would take away the Republic's future leader, and most likely its future.

Changes to §5:
- **The winter of 1849–50:** "What she wants of him she does not say yet."
- **By the spring of 1851:** she wants a house, his name, children and a man who comes home at night, and a farm on the American River would do. It is what the Republic wants of him too, all of him.
- **The night of the oath:** walking back from the levee, she asks once. He says neither no nor yes, and the June sailing is his answer.
- **Her silence about the child:** she will not have him by obligation, or take from the Republic by a child what she could not win from it by asking.

### 14.4 The first meeting (author, 10 December 2026, 19:26)

§14.3 is confirmed. The first meeting is in person. She finds out where he lodges, waits on the street he walks home by and surprises him with "You broke my father's nose", in a joking, accusing way. The Sunday plate follows.

## 15. Block 3 (§7–§8, 1853–1860), written 10 December 2026

§7 needs no change: none of the five CRs writes a line in it.

**§6:**
- `CR-111` L313: the refusal he keeps; the ride with Lot on Oʻahu, thrown at the stream crossing.

**§8:**
- **The opener and the Council:**
  - The opener (old L349) points back to §5. The police board of 1852 is the seed of 1856 (`CR-109`).
  - L351: the Council is his answer to 1851 and is not enough in 1856 (`CR-109`). The ledger quotes stay first, as they were.
- **The army and the settlement:**
  - L353: Castro the first general, Marcus his chief of staff, the arsenal on the Soscol ground (`CR-109`, `CR-112`).
  - L358: Sacramento as the pattern; the exceptions of 1852 (`CR-109`, `CR-112`).
- **1853–55:**
  - L361: the proof without a crowd, and its cost: *el Padrino*, the list, the three years of silence, San Pablo, Vallejo's loan (`CR-111`, `CR-112`).
  - L364: the staff's state, 1853–55. Kohler is named per the author's approval of block 2. The gazette is the Republic's and weekly from 1852 (`CR-109` D-45).
  - L371: the warning's speaker is Vallejo.
- **The army's succession:**
  - L385: the General Staff under Marcus.
  - Castro's last meeting (winter 1859–60) and death (February 1860, Monterey, Carmel); Marcus succeeds (`CR-109`, `CR-112`, told once).
- **1855–56:**
  - L390, after the ledger quote: Vallejo's reason, the step named, the warning, the gazette.
  - L392: the second Committee in two paragraphs:
    - the core and the handbills; Vallejo holds the arsenal and the money on Castro's Gavilan advice; Sherman resigns his command;
    - the call and the steamers; the Benicia wharf; no storming, no shot; the Plaza and the refusal to hang; the trials; Caleb's letter; Sherman's quarrel.
  - L394–L396: what Hawaii gives, the toast given away, the canoe. Frémont's 1856 campaign follows ("Thorne's tenant"; `CR-110` F8).
  - L398, as a paragraph after the ledger-quoted one: the narrow vote; the nomination by a delegate who voted no; Alvarado a guest; the parties' reasons, which do not agree.
- **Unresolved list:** items 6 and 7 narrowed by `CR-108`, `CR-109` and `CR-111`.

Still OPEN, as in `CR-111`:
- whether the second Committee hangs anyone before Elias returns;
- whether he keeps the First Ministry and the Superintendency;
- who presides in July 1856;
- Marcus Vance's part at Benicia.

`CR-111` rule 11 ("no new characters"; the assayers unnamed) is to be amended in stage 3 for Kohler and Pruett.

Preflight: 7 of 7 pass. Held for the author's reading before block 4.

## 16. Author's notes on block 3 (11 December 2026, 07:14) and the proposed answers

The author raised five concerns:
1. The second Committee is patchy: its grievance with Broderick; how it arises despite the remedies of 1851–52; Sherman's command and his reasons; how its claims are answered; whether Elias's citizens are forerunners of the Pacific Companies.
2. Vallejo's motive is unclear. The warning and the Benicia threat read as conflicted, and the "dismissable" reason is weak.
3. §8 chops the Confederation into scattered small paragraphs.
4. The "it works / don't do it" tic is overused and runs against Pacifica's ethos.
5. Settle the open points.

**Proposed answers, held for the author:**

**P-1. The Committee of 1856.** It follows the history (Casey, King, Cora, Coleman, Sherman, Wool's arms), translated into the Republic's institutions.

- **Grievance:**
  - Broderick's machine, built on the fire companies and the ward polls, carries the city elections of 1854–55 with repeaters. The roll lists who may vote, but the ward inspectors are his firemen and nobody checks the poll-books against it.
  - The city's contracts go to his friends. The sheriff, David Scannell, and the county jail are his.
  - James King of William's *Bulletin* prints it daily, including the Sing Sing record of James Casey, a Broderick supervisor. Casey shoots King on 14 May 1856, and King dies on 20 May.
- **Why the remedies of 1851–52 don't prevent it:**
  - They gave the merchants the police board and the grand jury, but not the ballot, the sheriff, the jail or the trial juries, which the sheriff draws.
  - In January 1856 the jury hangs in the trial of Charles Cora, who shot a marshal of the circuit court. To the merchants that proves the juries are packed, and Casey in Scannell's jail is Cora again.
  - The men of the police board reconvene the Committee under William T. Coleman, who sat on its executive in 1851 (corrected by CR-108-R11).
  - The handbills connect the city to Sacramento: Broderick's members carry the First Minister's majority, hence the "combined personal dictatorship".
- **Before Elias lands:**
  - The Committee takes Casey and Cora from the jail on 18 May and hangs them on 22 May.
  - Yankee Sullivan dies in its rooms on 31 May.
  - In early June it ships a handful of Broderick's ward men out on the steamer.
- **Sherman:**
  - He commands the government's militia division, not the Committee. A West Point man and manager of Lucas, Turner & Co.'s branch, he filed his first paper in 1853, and a declared resident may hold a militia commission. Vallejo commissions him in May.
  - Why he accepts: a bank lives on courts that enforce contracts, a soldier holds that only the state may hang, and he thinks the Committee a mob in good coats.
  - Why he resigns on 6 June, beyond the arms:
    - His militia is the Committee: the amnesty of 1852 mustered its companies in, and most of his rolls are its men.
    - His depositors are its merchants, and they are withdrawing.
    - The government will not let him fight before Elias brings a civil force. On Castro's advice Vallejo keeps the arsenal for the regulars and will not arm companies he cannot trust.
- **The citizens are forerunners of the Pacific Companies:**
  - They come as companies, enrolled on the Benicia wharf by Marcus Vance's staff. Each has a roll with every man's name (the Olompali practice), a captain it elects and a regular officer attached.
  - They are sworn as the circuit court's posse for thirty days and disbanded by date, and their rolls are filed with the court.
  - The Companies Act of 1888 counts these rolls next after Olompali. Its rule that a company may not hold arms at home is Sherman's lesson of 1856.
- **The claims answered:**
  - **Fraud:** the circuit court checks the 1855 poll-books against the roll the gazette has printed since 1851. False returns are voided and the offices won by them are vacated.
  - **A Registry Act:** ward inspectors are drawn by lot from the roll, poll-books are printed, and juries are drawn by the court clerk from the roll, not by the sheriff.
  - **The Consolidation Act of 1856:** city and county are merged, the rate is capped and the accounts are printed quarterly.
  - **Broderick:** he is not touched. His own seat was honest, and he cuts loose the men the audit names.
- **The Plaza and the trial:**
  - Elias refuses the crowd its hangings with an argument that works: they will be tried as Casey should have been, and a Republic that hangs the hangers without a court has made the Committee's case for it.
  - In August the six members of the executive committee who voted the hangings are convicted of manslaughter. They serve two years in the stone jail that the settlement of 1852 gave them (corrected by CR-108-R11).
  - The rest of the executive is fined and barred from office and militia commissions for ten years. The rank and file take the oath again under an act of oblivion.
- **Caleb's letter:** it says the next man to fill the steamers will not be Elias, so let the rolls go back to the court on the day.
- **Sherman's quarrel:** it is with the call. Elias answers it with the dated rolls, and Sherman is not wholly answered.

**P-2. Vallejo.** His reasons:
- The Confederation is his second treaty, after the convention of 1848.
- Hawaii will negotiate with a government, not with a suitor; only a minister can commit the treasury and the navy.
- A First Minister answers in the Assembly for policy, as a Superintendent never did: Vallejo brings the man's power into the light, where it can be questioned and censured.

He stands by it. The private warning of 1855 and the Benicia threat are cut. He gives the order on the wharf himself, beside Elias. The `CR-111` L371 sentence is withdrawn, so the canon "some correctly warn" stands alone. Private doubt can come later and stays private.

**P-3. §8 reordered into four sub-sequences.** Canon and ledger sentences are kept word for word, and paragraphs may be split.
- (a) The Superintendency, 1852–55.
- (b) The working community, 1852–59. The school paragraphs from after Oregon join it.
- (c) The Confederation, 1855–59, in one run:
  - talks and First Ministry;
  - the Committee;
  - 31 July;
  - what the Articles say (the 524 content, the member powers, Article XIV, dissolution, amendment, Hawaii's price);
  - ratification and the Chancellor;
  - the offices settled;
  - the Paris note;
  - Frémont;
  - the Reserve Bank;
  - the marriage, Kalama Island and Lahaina.
- (d) The border years, 1857–61:
  - Utah;
  - Oregon;
  - Pike's Peak and Washoe;
  - Castro's death in February 1860;
  - Lincoln;
  - preparations;
  - 1861.

**P-4. The tic.** "It would work, and it will not be done" and "it worked, and don't do it again" are cut. Refusals carry a working reason.

**P-5. The open points settled:**
- **The hangings:** Casey and Cora are hanged on 22 May, as in history. Hetherington and Brace are not hanged, because order is restored in June.
- **The offices:** at the Chancellorship Elias gives up the First Ministry and the Superintendency. This is the answer to "combined personal dictatorship": he holds one office. The Articles split the Superintendency: the mint and credit go to the Confederation (and in 1857 to the Reserve Bank); mines and revenue stay California's under its deputy, a staff man (unnamed).
- **The Council:** Pablo de la Guerra, the senior Councillor, presides in July 1856 and becomes First Minister in November.
- **Marcus at Benicia:** he plans the steamers' landings, enrols the companies on the wharf and leads the regulars' column under Castro.
- **Stage 3:** `CR-111` D-9, D-18, D-20 and the ledger's `open` on C-1855-FIRST-MINISTER.

### 16.1 Approved and applied (author, 11 December 2026, 07:36)

All five proposals of §16 are approved and applied, with two additions from the author:

- **The detractors:** the offices always go to someone from Elias's circle who supports and entrenches his programme. This is added after the offices are settled at the Chancellorship.
- **Sherman's scenes:** the author asked for his first meeting with Elias and the negotiation that brings him on board. Both are written as **[PROPOSED — CR-111]**, for the author's reading:
  - **June 1856, at the bank:** Sherman's objection to the call becomes the design of the dated rolls. He refuses the command, and Elias does not dispute "lucky in the man".
  - **Spring 1857, his price:**
    - his commission comes from the President and he answers to the law;
    - no company holds arms at home;
    - his reports are printed;
    - a colonel's pay, and he pays his own debts.
  - Then the oath at Monterey ("to the Republic, which is not the same as swearing to him") and Ellen's winter in Lancaster.
  - These close the canon [OPEN] on his appointment, naturalization and household.

**§8 now has four subheadings:**
- The Superintendency (1852–1855)
- The working community (1852–1859)
- The Confederation (1855–1859)
- The border years (1857–1861)

In the Confederation run, the Articles' content comes before the ratification. The ratification and Chancellor sentences (ledger quotes, kept word for word) now open the paragraph on the narrow vote. The Paris note and Frémont follow. Castro's last meeting and death move to 1860, before Pyramid Lake.

**Stage 3 follow-ups:**
- `CT-SHERMAN`: appointment, citizenship and household, if the author approves the scenes.
- The ledger `open` on C-1855-FIRST-MINISTER: resolved.
- `CR-111` D-9, D-18, D-20.

### 16.2 Sherman's hinges (author, 11 December 2026, 08:03)

**The author's notes:**
- "Sworn to the Republic, not to him" need not be said aloud: cut.
- The children's school need not be Catholic: cut.
- Sherman's reasons must go beyond pay, so do a deep dive into his biography for the structural hinges.

**Sources:** Marszalek, *Sherman: A Soldier's Passion for Order*, chapters 3–6; Sherman, *Memoirs*, chapters IV–V. Both were supplied by the author.

**Hinges taken into the 1857 paragraph (still PROPOSED):**
1. **Independence from Thomas Ewing.** Every civilian failure pushed him back toward Ewing's patronage: Chauncey salt wells, Lancaster, Kansas, London. In California he was "somebody". The Republic offers a post no Ewing gave him.
2. **The army as family.** The US Army had no vacancy, and its places went by political pull (the Pay Department, 1859). Historically he took Louisiana's seminary for soldier's work, and the Republic offers it two years earlier, with commissions by examination.
3. **Debts of honour.** The officers' trust money lost in the bank's failures, which he repaid by selling land for years; the assets that could repay it are in California.
4. **Order.** In 1856 Wool betrayed him and the Committee "wrote their own history". The Republic did what he said should be done ("some legal mode of redress"). He distinguished established government (California) from establishing government (Kansas), and the US is becoming Kansas.
5. **His American allegiance.** A new condition: he will not command an army in the United States. This fits his later canon role (Inspector-General, reserves, holding operations to written objects, no field command against the Union, negotiating with Grant) and his historical 1861 line to Louisiana.
6. **Ellen.** She thought Casey and Cora were hanged as Catholics and called the merchants pharisees. The Republic jails six of them. She still winters in Lancaster, comes back in 1858, and the grandparents keep the eldest.
7. **Irony.** In October 1857 the panic closes the Wall Street branch he would have run, which historically made him "the Jonah of banking".

**Proposed for the author, not written:** the *Lexington*, January 1847. Company F, Third Artillery (Sherman, Ord, Halleck) arrives at Monterey after Cahuenga. It is held under the standstill until the April suspension and then sent on to La Paz with Stevenson's regiment. Sherman misses the war again, but first sees the Republic's Monterey. This would explain the character bible's "returns to independent California".

### 16.3 Approved (author, 11 December 2026, 08:25)

- **The 1857 paragraph** and **the June 1856 first meeting** are approved and relabelled APPROVED — CR-111.
- **The condition** ("he will not command an army in the United States") is confirmed.
- **The 1847 arrival** is confirmed and added in §4 after the Kearny paragraph:
  - the *Lexington* reaches Monterey on 26 January 1847;
  - under the standstill the company may not land under arms;
  - the officers go ashore unarmed (Sherman, Ord, Halleck), and Sherman rides out along the Salinas to hunt;
  - the suspension sends the company on to La Paz with Stevenson's men, and Sherman sees no battle.
- **Mentioned to Elias at the first meeting**, as the author asked: Sherman first saw the coast from the *Lexington*'s deck, and Elias says the terms that kept the company in the bay were his own drafting. The 1857 paragraph's coast is "the coast he first saw from the *Lexington*".
- **Stage 3:** `CT-SHERMAN`:
  - the *Lexington* in 1847;
  - the June 1856 meeting;
  - the 1857 price and condition;
  - the oath of summer 1857;
  - Ellen's winter in Lancaster and her return in 1858;
  - the eldest kept by the Ewings.

  This closes the bible's "Open: initial appointment, naturalization, household choices".

## 17. Block 4 (§9–§12, 1861–1868), written 11 December 2026

**§9:**
- After the Protectorship paragraph (L479 on old main) (`CR-112`): California's assent, May 1861.
  - Vallejo lays the request before the two houses.
  - Alvarado's speech at Sacramento: his grievance first, then what an emergency is to the man it is given to, on the ground of 1836.
  - Vallejo's answer; he carries the advice and signs.
  - The letter: "go and ask them yourself".
  - The paragraph's [OPEN] is narrowed to the instruments and Hawaii's participants.
- At the end of §9:
  - `CR-110` F9: Frémont's Western Department (July–November 1861), the proclamation of 30 August, Jessie's midnight interview, the removal, and the escrow of the Mariposas rents.
  - `CR-112`: Valentin's death in June 1861; Alvarado's death at San Pablo in January 1862 (nobody sends; Elias reads it in the gazette); the funeral from St Mary's, Oakland, with Vallejo, Pico and Elias at one grave.

**§10, Fort Garland (`CR-110` K8):** Carson cannot read the convention he carries, and trusts it because it carries the compact's name. This was "the trust", PROPOSED by the drafter in `CR-110`; here it is APPROVED, flagged for the author.

**§12:**
- In the Party of 1866 (`CR-109` L662): Broderick has known Elias since the fire contracts of the winter of 1851–52; the audit of 1856 cut his repeaters loose and left him his seat.
- After San Miguel and Mora (October 1867):
  - Vallejo leaves the presidency in November 1867 and names no successor (`CR-112` D-8);
  - Carson dies at Taos in May 1868, a month after Josefa (`CR-110` T-2).

**Not added:** the Comparison of Thorne and Frémont (`CR-110` A2.1) is the Chronicler's form and goes to planning in stage 3. `CR-112` L568, L622 and L650 add nothing.

Preflight: 7 of 7 pass. Held for the author's reading before block 5.

### 17.1 Author's notes on block 4 (11 December 2026, 11:42)

Block 4 is approved, apart from two notes.

**1. Halleck (outside these CRs; `CR-064` is PROPOSED).**
- **Can he be president of the San José railroad without naturalizing?** Yes, if the rule is stated. The Incorporation Act asks a company's officers for residence, not citizenship, as the licence follows residence. A foreigner may not vote, hold a lode, hold office or command. The franchise is the company's, and the Defense Law lets the government take the line in war. This is added to the Halleck paragraph of §9.
- **The Jomini scene, winter 1854–55:** Halleck, back as a lawyer, argues before the register for the Benicia buyers under the Soscol act and dines with the Superintendent.
  - The two men read Jomini differently: places and lines for Halleck, what can be fed at the end of a road for Elias.
  - Elias offers him the academy's chair of military art, and Halleck refuses.
  - Elias keeps the lesson: such a man holds a place to its last ration.
  - It sits in §8 after the settlement paragraph.
- **The callback, §10 after the Canby paragraph:** the column does not storm Fort Craig; it takes the road behind it and lets Halleck's order keep Canby there.
- All three are PROPOSED — CR-064.

**2. Alvarado's speech, revised and PROPOSED again.** Its intention is now explicit: a warning in Solon's line, given when the Athenians voted Pisistratus his guard.
- He doesn't say the man is dangerous. Each of them alone would never give one man what all together are about to give.
- The danger is that the givers will not ask for the power back: 1836, and every year another emergency.
- The limit is theirs to keep: easy to raise a man up, hard to hold him once he stands too high.
- He asks for one thing: California's assent lapses unless the Protector asks for it again in person before the houses.
- Vallejo declines the condition as one laid on Hawaii's ally in Hawaii's quarrel, and it is not voted.
- The letter puts privately what the houses would not put in law.

### 17.2 Block 4 approved (author, 11 December 2026, 11:52)

Alvarado's speech and the two Halleck paragraphs (the Jomini dinner and Fort Craig) are relabelled APPROVED. The Halleck paragraph of §9 stays PROPOSED — CR-064, as `CR-064` itself is.

## 18. Block 5 (§13–§25, 1865–1902), written 11 December 2026

**§13:**
- **The San Juan lease:** consent general by 1873 (`CR-108` L739).
- **The Juárez credit:** Quiroz is the Republic's Sonoran merchant for it, and dies at Álamos about 1875, the first of the four (`CR-108` L742, D-34).
- **Frémont's dead charter, 1866–73:** the register's one published line; Paris, May 1873; no Arizona to govern; Jessie's pen (`CR-110` D-43).

**§16:** Soberanes before 1877 (`CR-108` §A10): the register of 1852 and his father's lost rancho; the 1861 examination; Mare Island and Kiyoshi; Jolo. The PROPOSED "qualified" sentence is replaced.

**§17:**
- **Puʻuloa** (`CR-108` §A9): who asks for each step; Kanoa and Cummins; the bench of 1876 (Allen, Harris, Judd). The gunboat is named for the dead lawgiver (`CR-112`).
- **The schools:** Ruth speaks in Hawaiian; Victoria asks; Elias's reason, the Court, kept beside canon's "minor".
- **May 1875** (`CR-112`): Martina's funeral; the three histories (1875, 1877), none mentioning Hawaii; the Pico House; Andrés's death; the conveyance rule saves Pico from the two English deeds.

**§19:** Sutter dies at Hock Farm, June 1880; the register never moves (`CR-110` A1.5).

**§20:** the last crossing, May–June 1886 (`CR-112` D-33, D-46).
- The platform at Santa Barbara on 31 May; Pico the next morning; Sonoma.
- Vallejo's private doubt, said thirty years late, replaces the 1855 warning cut from §8 (author, 11 December 2026, 07:14).

**§21, after the deathbed:**
- the *Memoirs* reaching the Realm;
- Carson's letter buried in the Colonel's Plutarch (`CR-110` D-31);
- the requiem at San Carlos (`CR-112`);
- Tumu hears the news read twice and dies in the winter of 1888–89, the last of the four (`CR-108` D-35).

**§25:**
- **The roll of deeds:** Cantúa's is the first name (`CR-108` L1057).
- **Vallejo College:** named in his lifetime; he does not attend.
- **The deaths:** Vallejo (18 January 1890), Frémont (13 July 1890), Pico (11 September 1894), Jessie (27 December 1902) and the passage of her papers.

**Unresolved list:** items 8 and 24 narrowed.

**Not on the page, by design:** "how his end judges Elias" (`CR-112`), the Comparison (`CR-110`) and the 1836 mirror at Puʻuloa (`CR-108` D-20, left to the reader).

**Stage 3 notes:**
- `CR-112`'s bent life of Vallejo ("names Elias First Minister with a warning (1855)") must follow §16.1: the warning is private and comes in 1886.
- `CR-108` D-35's flume case: "let in for a fee" afterwards.
- Caleb's death stays in the Donner void.

Preflight: 7 of 7 pass. This completes stage 2. Held for the author's reading before stage 3.

### 18.1 Author's notes on block 5 (11 December 2026, 12:58) and what was done

1. **Jessie, 1891:**
   - She goes west with her daughter for her health and the Realm's better-paying magazines.
   - The house is bought by subscription among the American-born women of the city's clubs and her readers, not by the city.
   - APPROVED — CR-110 (author's direction).
2. **Frémont's scheme:**
   - The Paris pitch: a rival to Huntington's line, trading on French resentment of the republic that armed Juárez; the Huntington treaty is misused as proof; the late-Empire Bourse.
   - July 1870 finishes it twice: the Franco-Prussian War and Grant's war.
   - The Paris sentence is given without OTL's exact terms, and the four death dates are reduced to month and year.
   - The April 1890 pension honours the Missouri emancipation proclamation of August 1861 in a Union that lived beside the Confederacy until its abolition in 1888–89.
   - APPROVED (author's direction).
3. **Consent:** PROPOSED.
   - The lever is the war: the Ute alliance, the Santa Rita peace and the Diné treaty; the clause carried by Caleb into the peaces of 1865–66.
   - The fight is the leasing bill of 1872 (Mountain Districts and Washoe), defeated by the General Staff's price of a Ute war, the New Mexican members and Elias.
   - The Homelands Act of 1873 extends consent to the seventeen nations of 1851.
   - **The Apache:**
     - leases are signed group by group, Naiche for the Chokonen at Bisbee from 1880;
     - royalties go to each signing group's Land Fund account and are drawn at the agency;
     - non-signers draw nothing, and raids are crimes tried in court and tracked by the signers' scouts;
     - Juh and Geronimo raid the Bisbee road, and the feud is part of what the royalty buys.
   - The ledger-quoted canon sentence is kept.
4. **Juárez:**
   - The rifles of 1865–66 are bought on Sonoran merchants' credit against future customs; the loan proper comes after Guaymas falls in September 1866. Folded into `CR-108`'s Quiroz sentence.
   - France leaves for its own reasons (Königgrätz, cost, guerrillas), and Pacifica's credit is not overclaimed.
   - The liberals are grateful and afraid: Baja, Guaymas, the customs lien, the Confederacy.
   - The maxim is understood as addressed to both neighbours.
   - PROPOSED; the ledger-quoted sentences are kept.
5. **Vallejo at Sonoma:** cold, not a reconciliation. He refuses to fight in public for three reasons: the only defenders are the Committee party; the irrigation counties are already the Land Fund's; and his own signatures (1855, 1861, 1865). His private doubt is said with his own complicity, and Elias does not agree. PROPOSED.
6. **Caleb's last meeting, Santa Barbara 1886:** the chapel; his oath of 4 July 1846; he will not watch California become a map of counties; the handshake on the wharf. Noe is nursing Julian, born in January 1886 (`CR-092`). PROPOSED.
7. **Soberanes:**
   - A younger son. His father refused, out of pride, to present his grant before the register's two-year cutoff of 1854; the Land Fund held it abandoned and sold it to the occupants, paid the father for his improvements, and he lost the house in 1858.
   - Rafael's lesson ("a man is what he can show; a younger son has only his examination") differs from Lydia's.
   - Rank: chief of staff of the Asian station from 1877, naval liaison at Jolo, then Marcus's chief of staff for the combined operation. §15's `CR-105` sentence is amended from "naval aide".
   - PROPOSED; `CR-108` §A10 and `CR-105` are to be amended in stage 3.

### 18.2 Block 5 revisions approved; further notes (author, 11 December 2026, 14:08)

The revisions of §18.1 are approved and relabelled: consent, the Apache, Juárez and Soberanes as APPROVED — CR-108; Caleb and Vallejo at Sonoma as APPROVED — CR-112.

**The author's quick fixes, applied:**
- Carson's letter is "dictated in Washington in 1847 and carried to him by Vallejo in 1848". Victoria has the book and the sheet entered in the coffin list, which is how the Chronicler knows.
- The requiem is in the Royal Presidio Chapel of San Carlos at Monterey, and Castro's grave is at the Carmel mission.
- The bench of 1876: Allen on the bench since 1857; Harris and Judd appointed by Victoria in February 1874 to steady a haole bench; Judd the brother of the Colonel she sacrificed in September 1873; three haole judges void the ordinances.
- "The register" is no longer a catch-all: the Treasury holds and pays the Mariposas escrow (§9, §13); the confederal railway office answers Frémont's company; Sutter petitions the chambers for a relief act, and the chambers never move.
- The three memoirs are written for the Monterey archive and sealed until each author's death.
- "History's two deeds in English" becomes diegetic: the Los Angeles lenders cannot pass off a deed of sale as a mortgage, or a deed for all as a deed for half.
- The gunboat's name moves beside the landing of February 1874.
- Pico's forgiveness is for 1846 and for what Elias made of the ranchos' California, which will not be a state by next summer.
- "Read out": the companies hold him dead to them, no company takes him, and his name is not spoken at their tables.
- Martina: "with her both of the godparents who stood beside him at the font are gone" (Caleb stood at the back and is alive).

**Three further notes, applied:**
1. **The schools ordinance** is fused into one motive: the planters' price for the bonds and for sitting on the Council. Victoria asks Elias to have the confederal officials require bilingual schools; he will not break the coalition over a language question he holds secondary to Pearl Harbor. Canon's "will not spend his capital on what he thinks minor" stays, as its last sentence.
2. **The age of sixty-eight:**
   - The vehicle is a constitutional statute carried by the Party's Senate majority in 1888, running from each office's next appointment. The ledger-quoted sentence is kept word for word.
   - The Truce exception is attacked as hypocrisy.
   - Sherman keeps the Commissions Board for his term, which squares with his death in office in February 1891, and says the critics are right.
   - Vallejo College also makes a mandarinate: the alumni cover for their own and look down on the unexamined.
3. **Raised companies:**
   - A council raises one for the land the Land Fund will not sell outright.
   - Young men enlist for five years for coin, the warrant and a warrior's standing, many from the bands that sign no lease.
   - Deseret raises them to keep its young men drilled and employed.
   - Warrant land comes from the Land Fund's unsold domain beside the line, never from a patent, and the neighbouring counties resent every return.

**Stage 3 additions:**
- `CR-027` and `CR-038` amendments: the schools motive, the statute and the exception.
- A `CR-074` note on recruitment.
- `CR-112` §A9: the memoirs sealed.

### 18.3 Snags and polishes (author, 11 December 2026, 14:27)

1. **The leasing bill of 1872:** it passes the confederal Assembly and fails in the Confederal Council, where Elias speaks against it.
2. **Soberanes's father:** paid the valuation of his improvements; with it he buys a house in Monterey and borrows against it until 1858.
3. **The age of sixty-eight:** the statute is carried by the Party's majorities through both chambers.
4. **Pico in June 1886:** "that everyone in the room knows he means to fold into counties", with no hindsight.
5. **Checked against §4:** Caleb's oath is 4 July (1846), as written there. Jessie gives Vallejo Carson's letter that winter (`CR-110`), so "carried to him by Vallejo in 1848" has its setup.
6. **Frémont's scheme in July 1870:** Grant's war puts the Mississippi and Texas under arms, closes the Gulf and shuts the Republic's ports.

**Polishes:**
- the duplicate lead-in on consent in §13 is trimmed;
- the schools motive is merged into one sentence ("will not spend his capital, or his coalition, on a language question he thinks minor beside Pearl Harbor");
- §17 is reordered: Puʻuloa, the schools ordinance, Martina and the memoirs, Emma, then the marriage;
- the double colon in "read out" is now a semicolon.

## 19. Stage 3 done (11 December 2026)

Authorized by the author at 14:33 ("Ok go ahead and proceed to stage 3"). Everything that is not storyline, on `integration/cr-108-112`:

- **Character bible and registry.** One integration note per person for 22 existing IDs (Elias, Caleb, Alvarado, Castro, Vallejo, both Picos, Sutter, Frémont, Carson, Larkin, Abigail, Silas, Sherman, Halleck, Marcus I, Soberanes, Broderick, Quiroz, Tumu, Hannah Thorne, de la Guerra). Quiroz and Tumu are named in their headings; the bible's stale open items for Sherman, Quiroz, Tumu, Hannah Thorne and Soberanes are closed, and Soberanes's superseded family line is replaced. New: `CT-JESSIE-FREMONT`, `CT-FREDERICK-KOHLER`, `CT-HENRY-PRUETT` (485 → 488). Registry profiles re-synced; `character_revision` records the pass.
- **Register and facts.** `change_requests.json` gains CR-108 to CR-112 (`approved_integrated_local_labels_retained`), with their fact lists; `approved_change_index.md` regenerated. `cr_facts.py apply` for CR-108, CR-109, CR-110 and CR-112: the deaths (Castro, Alvarado, Vallejo, both Picos, Sutter, Frémont, Carson, Jessie), Quiroz, Tumu and Hannah Thorne; event years for 18 May, 4 July and 2 August 1846, February 1851, 31 May 1851, Vallejo's exit in 1867 and the crossing of 1886; the Alvarado guard.
- **Ledger.** Amended from each CR's `## E`: C-1846-FOUNDING, -SOLANO, -STANDSTILL, C-1847-CAHUENGA, -MIWOK, -LONDON-DEBT, -QUERETARO, C-1851-CA-TREATIES (with the Homelands Act of 1873), C-1852-CONSTITUTION, C-1852-SUPERINTENDENT (ends 1856), C-1855-FIRST-MINISTER (open resolved: he resigns it at the Chancellorship, de la Guerra succeeds; ends 1856), C-1856-CHANCELLOR, C-1861-PROTECTOR (California's side), C-1867-JUAREZ-CREDIT (the sequence and Quiroz), C-1874-ORDINANCES. New: C-1852-SOSCOL (APPROVED — CR-112) and C-1857-SHERMAN (APPROVED — CR-111). 401 commitments, no problems.
- **CR documents.** CR-108 to CR-112 marked INTEGRATED with an integration revision each (CR-108 rev 20, CR-109 rev 11, CR-110 rev 10, CR-111 rev 8, CR-112 rev 6) and inline markers at `§A10`, `§A5.6`, `D-15`, rule 11, `D-9`, `D-18`, `D-20`, `K8` and Vallejo's bent life. Amendment notes in CR-022 (Pruett knows), CR-027 (schools motive), CR-038 (the statute and the exception), CR-058 and CR-061 (the Sonora credit), CR-064 (Halleck), CR-071 outline (consent and the Apache), CR-074 (recruitment), CR-105 (Soberanes) and CR-107 (Olompali cold open; Jessie's interchapter).
- **History and planning.** `historical_background.md` gains a CR-108 to CR-112 section of anchors and divergences, Alvarado's above all. `planning/elias_rise_to_power_1844_1861.md` is rebuilt around `CR-111` §A0–§A6 (premise, rules of telling, factional arc, ladder, friendship arcs, Abigail, the name). `planning/part_i_plan.md` carries the Comparison of Thorne and Frémont and the Book I scene designs. `skills/sierpinski_structure.md` records the cold open and the roster swap.
- **`AGENTS.md`.** The CR-108 to CR-112 paragraph, the registry count (488) and the workbook sentence (E266–E273).

**Left for the author:** whether Martina Castro de Alvarado and Lucien Maxwell are registered (both OPEN in the CRs); Kohler's death year (1864, the storyline's) is to be verified before scene drafting.

Preflight: 7 of 7 pass. Stage 4 (one fresh-context review, then a pull request) waits for the author's word.

## 20. Stage 4: fresh-context review and pull request (11 December 2026)

Authorized by the author at 15:12 ("Please go forward with Stage 4"). One fresh-context review (`CR-108-112-integration-review.md`): the storyline alone carries the approved story; no ledger quote or protected intent moved; 2 blocking, 5 substantive and 15 minor findings, all applied as recorded in the review's disposition. Preflight 7 of 7. Pull request opened for the author; merging to `main` is his.
