# CR-108, revision 16 — fresh-context review

I read `AGENTS.md`, `CR-TEMPLATE.md`, all of `CR-108.md` (revision 16), the cited lines of `master_storyline.md` and their neighbours, the cited lines of `character_bible.md`, the registry IDs, the ledger entries `C-1846-FOUNDING` to `C-1852-SUPERINTENDENT`, `C-1867-JUAREZ-CREDIT` and `C-1874-ORDINANCES`, and the sibling drafts `CR-109` (rev. 7), `CR-110` (rev. 7, the copy in `review-inputs`), `CR-111` (rev. 5) and `CR-112` (rev. 3). I ran `preflight.py --draft` (0 errors, 1 expected warning for `CR-110`) and `cr_facts.py preview` (clean). History was spot-checked by grep in the scans of Bancroft IV and V, Miller, Rosenus, Haley, Dwyer and Turner. I read no `-review`, `-outline` or `outputs/sessions` file. I changed nothing; this file is my only output.

## 1. Summary

**Verdict: needs fixes first.** The design is sound and I found no conflict with protected intent, no new invented named character, and no hard contradiction with APPROVED canon. The problem is bookkeeping. Revisions 9–16 changed the body (La Brea, Providencia, the early convention, the borrowings of `CR-111`) and left `§A0`, `## B`, `## C`, `## E`, `§A11` and the status block at revision 8. An integrator who follows `## B` would write the superseded "solo turn" at Providencia and would miss La Brea altogether, while `CR-112` says that `CR-108` carries both. Three blockers, all mechanical. Ten substantive findings, of which two need the author (S1, S5).

## 2. Blockers

### B1. Providencia: the superseded "solo turn" survives in five places, against `D-43`, `CR-112` and Bancroft

**Problem.** The body and the decision say Elias does not turn the riflemen:
- §A2.2: "the verdict is his, the argument is Wilson's and the promise is Pico's"; "the riflemen, fewer than fifty under Captain Gantt".
- Revision 11 note: "Elias does not turn the riflemen alone."
- `CR-112` §A4, Scene 1.4: "Elias does not turn the companies. He finds the objection nobody had asked for, and knows whose answer it needs."

The following still say the opposite:
- §A0.1: "turning two companies of foreign riflemen at **Providencia** without a shot on one cold sentence about land titles", and "(`M17`: Caleb gets him past the pickets; the sentence is his)".
- Revision 4 note: "turning the riflemen at Providencia without a shot".
- §A3.2: "the kind of sentence that turned the riflemen at Providencia"; "the man who turned two companies".
- `## B`, `L216`: "the riflemen's camp at Providencia with Caleb (Elias's solo land-title turn)".
- `D-13`: "the riflemen's camp at Providencia with Caleb", with no "superseded by `D-43`".

"Two companies of foreign riflemen" is also wrong as history: Sutter had one company of about 100 foreign riflemen under Gantt and one of about 100 Indians under Rufus (Bancroft IV), and fewer than fifty riflemen were left at the gulch.

**Proposed fix.** Rewrite §A0.1's first win as "finding the riflemen's real objection and fetching the one man who can answer it". Replace the two phrases in §A3.2 ("the sentence the riflemen heard on the eve"). Rewrite the `L216` impact note (see B2). Mark `D-13` "Providencia superseded by `D-43`". `CR-111` §A2, rung R2, has the same stale text ("the solo turn is `CR-108` A2.2 | One sentence on land titles, in their camp, at night") and must change with it.

### B2. `## B` Impact notes are at revision 8; `CR-112` hands `L218` to this CR and this CR does not list it

**Problem.** `CR-112` `## B`: "§3, `L218`–`L224` (1844–45). Carried by `CR-108`: La Brea and the ford; Elias beside McKinley and Wilson; Pico on the hill; the christening." `CR-108` `## B` has no entry for `L218`, `L220` or `L222`. Its header says "(`D-1`–`D-45` approved)" but nothing from `D-39`–`D-45` is in it:
- `D-45` La Brea and the customs house (`L216`, `L218`).
- `D-43` Providencia with McKinley, Wilson and Pico (`L218`).
- `D-44` why the convention meets early: Bandini, equal delegations, the general's two thirds in law (`L230`).
- `D-40` the baile; the date of the 1836 table (`L220`).
- `D-42` the print of Olompali (`L234`); the critics of the standstill with faces (`L238`); the Battalion's wages (`L240`); "no pamphlet".
- `D-39` the two founders and the remembered sentence (`L203`–`L207`).
- `D-38` Castro's refusal (`L257`).

"Pico on the hill" is in no section of `CR-108`; it exists only in `CR-112` §A4.

**Proposed fix.** Rebuild `## B` from the body, one entry per storyline line (the list is in §6a below). Agree with `CR-112` who writes the `L218` sentence; I recommend `CR-108` writes La Brea and the gulch in two sentences and `CR-112` adds the hill, Sonoma and the eighth day.

### B3. The 1845 action is called "Cahuenga" in four places

**Problem.** Canon `L218`: "At the Battle of Providencia on 20–21 February 1845". Canon `L238`: "At Cahuenga on 13 January 1847". `CR-112` §A4: "Canon calls the action of 20–21 February 1845 the Battle of Providencia and keeps 'Cahuenga' for the capitulation of January 1847 … This draft follows it." In `CR-108`:
- line 5: "on the eve of Cahuenga it is Caleb who gets the answer about the land";
- line 10: "**Cahuenga (`D-43`; `CR-112` `Q-12`, `Q-17`):** Elias does not turn the riflemen alone";
- `D-43`: "Revision 11, Cahuenga: the verdict on the eve; McKinley and Wilson in the gulch";
- `## Sources`: "**Cahuenga and the council of 1846 (`D-43`, `D-44`)**".

The same file uses "Cahuenga" eleven times for January 1847 (`C-1847-CAHUENGA`, §A4.3, §A5.3). `D-43` is machine-read.

**Proposed fix.** "Providencia" in all four; in `## Sources` keep "(Bancroft's 'Cahuenga')" once in brackets. `CR-112` `## E` has the same slip twice ("the hill at Cahuenga", "the eve of Cahuenga").

## 3. Substantive

### S1. Castro's refusal is dated October 1847 everywhere, but its dialogue belongs to late 1848 (needs the author)

`D-38`: "the patron–client tie of 1844 ends in October 1847". `CR-111` §A1, phase 6: "October 1847 … Castro asks for a share and is refused". `CR-109` A1.6: "In 1847 Castro asked for a share". `CR-112` §A1: "In October 1847 Castro is refused a share of the gold".
Against that, §A5.6 has Elias say: "mine were registered as a private surveyor before I held the Mines office", and "Castro throws back the envoy's commission at Querétaro and the sealed registry itself". In October 1847 nothing is registered (the sealed registry is "Spring 1848", §A5.6 step 3), there is no Mines office (late 1848, `L264`), and Elias has not yet gone to Querétaro.
**Fix.** Either keep October 1847 and rewrite the exchange in the future tense ("no officer of the executive will hold a share; mine will stand in a private surveyor's name"), moving Castro's two retorts to the testimony of 1851–52; or move the scene to late 1848 and correct four drafts. The first is cheaper.

### S2. "Caleb only watched" contradicts revision 15

§A2.2, the eve: "it is Caleb who gets the answer, from a man he walked the trail with". Same section, "The night he knows": "Caleb, who got him past the pickets and then for the first time only watched". `CR-111` R2 repeats "for the first time only watches". After revision 15 Caleb does the decisive thing on the eve. **Fix.** "Caleb, who got the answer and then watched what the boy did with it".
Related: "the night he first knows that a sentence of his can move armed men" now overstates. The men moved on Pico's promise. Say what he knows: that he can find the sentence a room is waiting for.

### S3. §A11 is superseded by `CR-109` and contradicts it

`CR-109` `## B` asks: "`CR-108` §A11: replace the scope with a pointer to this CR." Not done. §A11 still says:
- "CR-109 (proposed number)"; line 71 says "CR-109 (unwritten)"; line 79 says "draft, on `draft/cr-109`".
- "The 1852 bargain. The Americans get the vote and the Assembly." `CR-109` A3.1: they vote from 31 May 1851 by residence.
- "it becomes a question of whether militia service against the vigilantes, or in the licence police, earns the vote." `CR-109` A1.1 keeps the service route to "foreign residents who bore arms for the Republic in 1846–47"; Marcus "has no service route".
- "Broderick (`CR-072`), the free-soil machine" as an opponent. `CR-109` A3.2: "the Republic gets its first friend among the newcomers' leaders".
- "In 1850 the American party elects him". `CR-109` A2.3: Elias is sounded first, declines, and Vallejo "wins with both".
**Fix.** Cut §A11 to three lines and a pointer. Note also the small mismatch on the service clause: `CR-108` §A4.2 says "in 1846", `CR-109` "1846–47".

### S4. Stale cross-references to an outline and to its question numbers

The draft cites "`CR-112` outline §C2 / §C3" (lines 7, 8, 10; §A2.1 twice; `D-43`; `D-45`), "`CR-112` §C2" (§A2.2), and `Q-12`, `Q-13`, `Q-17`, `R-6`. In `CR-112` revision 3 the scenes are §A3 (La Brea) and §A4 (Providencia), and the questions are decisions (`D-30`, `D-12`/`D-17`, `D-13`, `D-21`). A canon record must not point into a writer's outline. Also: `CR-111` "R11" and "C0", `CR-109-review`-style tags `S1`–`S13`, `M1`–`M17` scattered through the body refer to earlier reviews and mean nothing to an integrator. **Fix.** Repoint to `CR-112` §A3/§A4 and its `D-` numbers; strip the review tags from the body.

### S5. The Sobrante ruling ignores Soscol (needs a sentence, perhaps the author)

§A7.3: "The **Sobrante** … is **void**. The register asks who granted, when, and whether the grantor could." `CR-112` §A7.3 (`T-5` Case A): "the register holds Soscol void as a grant, in the same term as the Sobrante. The Assembly then settles it by act … Sutter gets no such act … the reason not given is that Vallejo is President." `CR-108` states the rule and its cost to Sutter ("his godfather's revenge by statute") without the one fact that makes Sutter's charge bite. The Sobrante ruling is now told in three drafts (`CR-108` §A7.3, `CR-110` A1.3, `CR-112` §A7.3). **Fix.** One sentence in §A7.3 pointing to `CR-112` §A7.3, and one owner for the storyline sentence (I suggest `CR-108`, with `CR-112` adding Soscol).

### S6. Canon departures not listed under `## Canon tensions`

- `L257` (APPROVED): "reports the discovery formally, in confidence, to President Pico and the Council of State". §A5.6: "to President Pico and the provisional executive council". The change is right (`L282` creates the Council of State in 1852), but it rewrites an APPROVED sentence silently.
- `L878` (APPROVED): "he will not spend his capital on what he thinks minor". §A9.3 gives a different reason ("if he strikes down the Council's first act, he proves the Council is his puppet") and labels it "canon's reason". Canon's reason is half of it. Say whether "thinks minor" stays.
- `CT-SOBERANES` (registry, PROPOSED): "a lieutenant at Mare Island between cruises"; "Manila gunnery service in 1873". §A10: "instructor at Mare Island and mentor to Kiyoshi from **1872** through 1876". Reconcile or list.
- `T-6` and `T-8` were decided Case B (amend canon) and carry no fact-change block; write "Fact changes: none" under each, as `CR-109` does.

### S7. Canon facts the draft ignores

- `L298`: "Henry Pruett, a San Antonio man who shared the Mexican captivity". He marries Abigail and is the legal father of Elias's eldest son. §A1 never puts him on the Llano, the Jornada or at Tlatelolco. One line would do, and the reader of Book II needs it.
- `L243`: the Colonel is hanged "beside Hipólito Salazar". §A1.2 introduces "Captain Damasio Salazar". Two historical Salazars, six years apart, both tied to Elias's losses. Add a collision note so that nobody merges them.
- `L228` (Gavilan): the draft goes from the Carquinez grant (§A2.6) to Santa Barbara (§A3) with only a date in passing. Add a pointer line to `CR-110` F2 and `CR-112` §A6, since §A4.3 counts Gavilan as the first of "three meetings in one contest".
- `L210` and `L212` are changed by §A1.2 (the guard returns the Plutarch and is posted at Tlatelolco; the road home is two years by Zacatecas, Durango, Sonora) and are not in `## B`.

### S8. `## E` is incomplete for what the draft changes

- **Commitments.** `C-1867-JUAREZ-CREDIT` is not listed, although `D-34` makes Quiroz the Republic's merchant for it. Note the dates: the ledger entry runs `from = 1865`, the draft says "1865–66", `L742` says "As France withdraws". Consistent, but say so.
- **Ledger quotes.** Five entries the draft amends carry verbatim storyline quotes (`L232`, `L238` twice, `L257`, `L285`). `ledger.py check` fails if integration rewrites those sentences. The draft should warn the integrator, or give the new quotes.
- **Registry notes missing:** `CT-WILLIAM-HARTNELL` (the customs house of 1844; not told; the general clause; "being used"), `CT-PABLO-DE-LA-GUERRA` (customs house; the night session; reads the treaty in 1851), `CT-FREMONT` (the gate; "one contest"), `CT-STOCKTON` (the first test), `CT-THOMAS-HART-BENTON` ("renegade dragoon"), `CT-RUTH-KEELIKOLANI`, `CT-EMMA` (Cummins), `CT-LOST-SON` (his school's language), `CT-BRIGHAM-YOUNG` (the wages), `CT-ANDRES-PICO`. `CR-112` lists Hartnell for the same scene.
- **Stale line references in `character_bible.md`:** "line 864" is item 11 (the Chronicler); item 12 is line 865. "line 646 … and line 650" for `CT-SONORAN-MINER` and `CT-MIWOK-GUIDE`: the entries are at 644 and 648; line 650 is a rule.
- **Martina Castro** has a recurring part across `CR-108` and `CR-112` (godmother, the baile, the message of 1862, her funeral of 1875). Consider registering her.

### S9. `## C` and the status block lag the body

- `## C` has no set piece for La Brea or the gulch (both approved scenes of this section) and still files the baptism (mid-1845) and the table (late November) as one piece, "1845".
- Line 3 says "All decisions `D-1`–`D-45` APPROVED"; `D-26` still reads "the captives' deaths `VERIFY`" while `## Sources` says they were checked.
- "Merge order (`B3`)": names only `CR-107` and `CR-110`. The agreed order is `CR-108` → `CR-110` → `CR-109` → `CR-111` → `CR-112` (`CR-112` status). The template's "Standalone merge check" bullet is missing under that name, and the draft now carries forward references to all four siblings (see §6c).
- The Decisions table is broken by a blank line before `D-39`; `D-39`–`D-45` render outside the table and may not be machine-read.

### S10. The 1855 paragraph in §A5.6 is out of place and out of order

"**1855 does not change this (`CR-112` §A7.2).** … his Monterey house is sold … a second debt is incurred". It sits inside the deed of October 1847, depends wholly on `CR-112`, and cannot be integrated before `CR-112`. It also strains "No pamphlet … each tie ends on a rule and without a quarrel": by 1855 the tie has not ended. **Fix.** Leave one clause here ("see `CR-112` §A7.2 for 1855") and let `CR-112` own it.

## 4. Minor

- **M1.** §A2.6: "Pico grants him the rancho on the strait (`L216` context)". The line is `L222`; it is never anchored.
- **M2.** `L218` is cited bare in §A2.1 before its anchor in §A2.2.
- **M3.** §A2.3, "spring 1845": "*Hist.*: Castro offered to buy it in 1845". The offer was made at the fort in November 1845, with Castillero (Bancroft IV; `CR-112` §A5). In spring it is only a wish.
- **M4.** §A2.2: "Sutter brings two companies to Micheltorena at Santa Barbara in early February". He joined at Salinas in January and they marched from there on the 13th (Bancroft IV). `CR-112` §A3 has "January".
- **M5.** "Lieutenant Manuel Cantúa": Bancroft V has "Alferez Manuel Cantua". See §5.
- **M6.** `## Sources`: "Queen Victoria Kaʻiulani's 1873–74 administration". She is Victoria Kamāmalu; `CT-KAIULANI` is only the ID. Princess Kaʻiulani is a different person (`CT-KAIULANI-CLEGHORN`).
- **M7.** "Hartnell as agent to the bondholders" (Depends on). Canon's "bondholders' agent" (`L287`, `L292`) is London's man, who protests against Hartnell's pupils. Write "the Republic's agent in London".
- **M8.** §A8 cites `L282` for "four bureaus"; `L282` names functions, not bureaus. Say the bureaus are this CR's.
- **M9.** §A0.5 "Canon §2 already says …", then "Revision 2 keeps … Revision 6 (`D-25`)": revision history inside the design text. Move to the status block.
- **M10.** §A3.2 "barely a year naturalized": baptized mid-1845, so eleven months. Fine; `CR-112` §A5 fixes the christening at "five" months before 6 November, i.e. June. Give the month once.
- **M11.** §A2.1 heading "October–November 1844"; `CR-112` has him at the customs house "from the end of September". Harmless; align.
- **M12.** La Brea: `CR-112` has Elias wrong about the eighth day (`D-20`, `D-39` there). `CR-108` says "It is as the boy said" (of the ford). Add half a sentence so the two do not read as a contradiction.
- **M13.** `CR-109` A1.7 cites `CR-108` §A5.2 for Elias telling Vallejo himself and asking pardon. §A5.2 says only "he learns he negotiated blind". Add the clause.
- **M14.** The mother's name: `## B` lists `L2158` and the bible, not the storyline's own mentions (`L191` "Mrs Thorne", `L195`, `L197`).
- **M15.** `CR-110` still "Depends on CR-108 (draft, revision 8)". Not this file's, but it merges next.
- **M16.** `VERIFY` tags left in an "all approved" draft: Kendall on the news of December 1841; the *cascarón*; the flume analogue; "Prince of Entertainers" author.
- **M17.** Title says "1840–1852; Puʻuloa 1874–1876"; the body also fixes 1853–1889 for Quiroz, Tumu and Soberanes.

## 5. Historical spot-checks

| # | Claim (*Hist.*) | Result | Where checked |
|---|---|---|---|
| 1 | 18 Nov 1844: death without quarter for foreigners who join | Confirmed | Bancroft IV |
| 2 | Micheltorena leaves Monterey on the 22nd, about 150 men | Confirmed | Bancroft IV |
| 3 | Castro comes from the Tulares, joins at La Brea near San Juan, reluctantly | Confirmed | Bancroft IV |
| 4 | Standoff at Santa Teresa / Laguna Seca; treaty | Confirmed | Bancroft IV |
| 5 | Sutter "brings two companies … at Santa Barbara in early February" | Wrong in detail: joined at Salinas, January; one rifle company (Gantt), one Indian company (Rufus) | Bancroft IV |
| 6 | Fewer than fifty riflemen under Gantt; McKinley and Wilson; the land objection; Pico sent for and comes in person | Confirmed | Bancroft IV |
| 7 | Losses: a horse, and by rumour a mule; Miller's two horses | Confirmed, both | Bancroft IV; Miller |
| 8 | Pico governor by the assembly's vote five days before (15 Feb) | Confirmed | Bancroft IV |
| 9 | 1845 split: two thirds of the revenue to the general | Confirmed | Bancroft IV |
| 10 | Monterey taken 3–5 November 1836 | Confirmed | Miller |
| 11 | 1840: foreigners arrested, some forty sent to Tepic | Confirmed (47 reached San Blas; trial at Tepic) | Bancroft IV; Miller |
| 12 | Castro and Alvarado at Sonoma, 3–6 November 1845 | Confirmed | Bancroft IV |
| 13 | Castro's offer to buy New Helvetia, 1845 | Confirmed for November 1845, not spring | Bancroft IV |
| 14 | Bandini's proposal of 2 March 1846; decree of 13 May for 15 June | Confirmed | Bancroft V |
| 15 | Castro's junta of April 1846 disowns Pico's confirmation | Confirmed | Miller |
| 16 | Manuel Cantúa killed at Olompali, 24 June 1846 | Confirmed; rank is *alférez*, not lieutenant. Bancroft: Cantúa killed, Agatón Ruiz badly wounded | Bancroft V |
| 17 | Vallejo released 2 August 1846 on a pledge | Confirmed (paper dated 2 August, witnessed by Sutter) | Rosenus |
| 18 | Pablo de la Guerra acting administrator of customs, 1844 | Confirmed | Bancroft IV |
| 19 | Hartnell his first officer and interpreter | Not found in my scan | Bancroft IV |
| 20 | Houston sworn in on 13 December 1841 | Confirmed | Haley |
| 21 | Congress declined a military march; Lamar recast it as trade | Confirmed | Haley |
| 22 | Houston's word to the Comanches, 1843 ("no longer a chief in Texas") | Confirmed; the two captives sent home not found | Haley |
| 23 | Houston baptized a Catholic (Nacogdoches) | Confirmed | Haley |
| 24 | Bonaparte wrote against Paoli | Confirmed (the paper of June 1793); "within weeks" is loose | Dwyer |
| 25 | Battalion pay went largely to the church | Not found by grep; agrees with general knowledge | Turner |
| 26 | Alvarado's wedding at Mission Santa Clara, 24 August 1839 | Place confirmed, date not found; Miller has him absent, married by proxy | Miller |
| 27 | Council House: 19 March 1840, Fisher, Howard, about 35 and 7 dead; Santa Fe expedition: McLeod, Anton Chico, Laguna Colorada, Salazar, Elías González, 13 June 1842 | Not in the scans; agrees with the standard accounts as I know them, not re-fetched | — |

Twenty confirmed, one wrong in detail (5), two right but misplaced or mis-ranked (13, 16), four not found. **Cantúa holds**: the OPEN item can be closed, with the rank corrected. A second Manuel Cantúa appears in Bancroft V among the Los Angeles rebels of September 1846; the name was not rare, and it does not disturb the Olompali entry.

## 6. Integration readiness

### a. Storyline passages to rewrite or extend, and whether `## B` covers them

| Line | What changes | Covered in `## B`? |
|---|---|---|
| `L191`, `L195`, `L197` | "Hannah" | No (only `L2158`) |
| `L203` | Council House with an active Elias; two founders | Yes, without `D-39` |
| `L205`, `L207` | Llano, Jornada, Tlatelolco, release | Yes |
| `L210` | the guard returns the Plutarch, is posted at Tlatelolco | No |
| `L212` | two years home by the interior road and Sonora; the hunch | Only under `L205`–`L207` |
| `L216` | fort on credit; customs house | Partly; stale "solo turn" |
| `L218` | La Brea; Providencia | **No** (B2) |
| `L220` | font, Martina, Caleb unbaptized, the table in late November, the baile | Vaguely ("§3") |
| `L222` | none needed | — |
| `L230`, `L232` | 18 May; overreach; night session; Solano; service clause | Yes, without `D-44` |
| `L234` | casualties, Cantúa, the print | Yes, without the print |
| `L236` | Stockton's dates and the first test | No |
| `L238` | standstill's first test; the critics | By phrase, not number; no critics |
| `L240` | wages; Marshall leaves; Benton's phrase; Vallejo declines the stand | Misfiled under `L234` |
| `L247`, `L257`, `L264` | Big Bar, the seven, the deed, the clause, the bridge | Yes; "Council of State" not flagged; Castro's refusal absent |
| `L259`, `L262` | Quiroz on the Rules Board; the fort as licence station | No |
| `L276`, `L282`, `L292` | close the OPEN markers | Yes |
| `L280` | Sutter's titles, August 1850 | Vague ("§5 or §6") |
| `L285` | Upper Mokelumne, template, flume case, police | Yes |
| `L739` | consent general by 1873 | No |
| `L742` | Quiroz at Álamos | Yes |
| `L836` | Soberanes | Yes |
| `L872`–`L878` | the four steps, the two aliʻi, the bench | Yes; `L878`'s reason not flagged |
| `L1057` | Cantúa's name opens the roll | No |
| `L2158`–`L2182` | unresolved list | Yes |
| top index | a "CR-108 integration" paragraph and coverage comments | Not mentioned |

### b. Lines that this draft and a sibling both rewrite

- `L218`: `CR-108` and `CR-112` (`T-1`). `CR-108` first.
- `L220`–`L224`: `CR-112` adds Sonoma. `CR-108` first.
- `L216`, `L228`, `L238`, `L240`, `L243`, `L247`, `L249`: `CR-110` (Sutter's story, Gavilan, Fort Leavenworth, the letter). `CR-108` first; then `CR-112` adds a sentence at `L228` and a clause at `L247`.
- `L232` `[OPEN]` on franchise: `CR-108` narrows it, `CR-109` closes it. Do it once, with `CR-109`'s text and the service clause inside it.
- `L257`: `CR-108` (the seven, the registry), `CR-111` (`T-2`), `CR-112` (Alvarado).
- `L264`: `CR-108` (Quiroz), `CR-109` (the $20).
- `L276`, `L282`: both `CR-108` and `CR-109` close OPEN markers; `CR-109` and `CR-111` add the ratification.
- `L280`: `CR-108` (Sutter), `CR-109` (Occupancy Act, the chair declined), `CR-112` (Pico).
- `L285`: `CR-108` (the treaty), `CR-109` (police). `CR-108` first.
- `C-1846-FOUNDING` and `C-1847-LONDON-DEBT`: amended by both `CR-108` and `CR-109`.
- `CR-107` Book I grid: `CR-108` (`T-9`), `CR-110` (roster and placement), `CR-111`.

### c. What cannot go in alone

- `CR-110` waits on `CR-108` for all of Sutter and for 2 August 1846.
- `CR-108` carries forward references that must stay out of the storyline until the sibling lands: the Plutarch's burial and Carson's letter (`CR-110`); the gazette that "never shows" the print, the $20 fight, the examination "not his idea" (`CR-109` A1.8, A1.9, A2.1); "`CR-111` R11"; the 1855 paragraph and the Sonoma tour as the reason for the late table (`CR-112`).
- `CR-112` cannot be integrated at `L218` until B2 is settled.
- `CR-109` `D-15` and `D-21` are still PROPOSED there; `CR-108` §A5.4 ("the Chronicler … says so in one dry sentence") and §A5.3 lean on them.

### d. What still needs the author

1. S1: when Castro is refused, and in which words.
2. S5: who owns the Sobrante/Soscol sentence.
3. Cantúa's rank (*alférez*), now that the name is confirmed.
4. The north-bank flume analogue, or leave to say "a flume company" without one.
5. Hannah's later life (may stay OPEN).
6. His check of Kendall (the ears) and of the Ortiz source.
7. The baile's details, "his to choose".
8. Whether `L878`'s "what he thinks minor" stays (S6).

### e. Entries integration needs that the draft does not list

- Ledger: `C-1867-JUAREZ-CREDIT` (note); new quotes for the five amended entries if their sentences change.
- Registry notes: the ten people in S8; `display_name` for `CT-THORNE-MOTHER` as well as the two finders.
- `canon_facts.toml`: the draft tracks three names only. Four drafts now rest on these dates, so I would add event facts for the convention's opening (18 May 1846), Vallejo's release (2 August 1846), Caleb's oath (4 July 1846) and the Treaty of the Upper Mokelumne (February 1851).
- `change_requests.json`: the entry with `"facts"`; closing of Unresolved #3 and #4.
- `CR-107.md` and `book-agent/skills/sierpinski_structure.md` (listed) and `beats`-level placement of the cold open.
- `AGENTS.md`: a current-canon paragraph for `CR-108`; the registry count stays 485.

### f. Size

About thirty-five storyline paragraphs in six sections: §2 (five, rewritten), §3 (four), §4 (eight), §5 (nine), §13 and §16 (one clause each), §17 (three), the roll at `L1057`, and eight items of the unresolved list. I estimate 2,500 to 3,500 words of new synopsis if the scenes stay at one or two sentences each. Beside it: about fifteen `character_bible.md` entries, three registry renames and some twenty notes, nine ledger entries, `historical_background.md` (the whole of `## Sources`), `CR-107` and the structure file. It is the largest of the five, and the other four all write on top of it. Half a day for the storyline alone, after B1–B3 and S1 are fixed; integrating from the present `## B` would produce errors.

## 7. What works

- **The cold open.** Olompali in Elias's point of view, the flag three weeks old, the single forward flash, then Taos. It gives a question, a danger and a changed history in one scene.
- **The Jornada.** The knife that pays for water is the knife he would have fought with; *son* becomes *Elias* without comment. The best pages in the draft.
- **Tumu and the clause.** "The money is ours; the leave is the Republic's." A promise lost in a template and noticed by the one man who heard it is the draft's sharpest image of what Elias's gift costs.
- **Caleb.** He never refuses and never preaches. He gets the answer on the eve, takes a quarter, will not kneel, and swears on the Fourth of July.
- **The 1836 table and the baile.** The insult, the refilled glass, then the dance: the lesson is acted before it is spoken.
- **Hawaiians on both sides at Puʻuloa.** Kanoa and Cummins turn the Council from a cartoon into a political wrong.

**Over-explained or repeated.** "Verdict first" is named in almost every section. "Why older men keep handing him the keys" appears three times. Several scenes end on "What it is for" or "What Elias learns", against the draft's own rule that no scene ends on a stated lesson; mark every one as a design note or cut it. The exchange at the gate is called his "sharpest early diplomatic win" and "outplaying both … in a single stroke"; the scene shows it without the label.

**Where a reader loses the thread.** §A5.6 runs from October 1847 to 1855 in one list item. §A2 moves from the fort to Monterey to La Brea without a date line between them. The revision notes inside the body (`S7`, `M11`, `B2`) interrupt every second paragraph.
