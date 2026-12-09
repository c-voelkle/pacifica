# CR-109, revision 7 — fresh-context review

**Access and conduct.** I read `AGENTS.md`, `CR-TEMPLATE.md`, the whole of `CR-109.md` (revision 7), every storyline line it cites (`L163`–`L662`) with neighbours, the ledger entries it names, the registry records of its people, and the relevant parts of `CR-108.md`, `CR-111.md`, `CR-112.md` and `/home/claude/review-inputs/CR-110.md`. I did not read any `-review` or `-outline` file or anything under `outputs/sessions/`, so I cannot see what `ST-1`…`ST-8` or the `H-` list say. I ran `preflight.py --draft` read-only (0 errors, 1 expected warning on `CR-110`). History was checked in the book scans (Salomon, Haley, Dwyer, Turner, Rosenus) by grep and on three web pages. I changed, moved and deleted nothing; this file is my only output.

## 1. Summary

**Verdict: needs fixes first. The fixes are small; the design is sound.**

The draft does what the author asked. It makes the Republic's survival believable by wins that cost something, with no new named character. I found no contradiction with approved canon that the draft would have to give up, and no breach of protected intent. Dates and ages check.

Two things block integration as the file stands. The Impact notes and the ledger and registry lists were not brought up to date for revisions 6 and 7, so an integrator who follows `## B` would drop about a third of the approved content. And the draft gives two different definitions of who pays the $2 licence, which decides what `L264` says and what the Chinese pay. Both are an hour's work.

Beyond that there are a dozen substantive points. Most are cross-draft seams: `CR-112` asks `CR-109` for two things it has not received; `CR-110` handed over three things and got one; the word "register" means two different books.

## 2. Blockers

### B1. `## B` and `## E` stop at revision 5

**Problem.** Revisions 6 and 7 added `D-24`–`D-37`. `## B` mentions only two of them (`D-27`, `D-29`). The body cites `L163`, `L222`, `L269`, `L278`, `L289`, `L298`, `L300` for the new material, and none of these has an impact line for it.

| Added content | Body | Canon line it lands on | In `## B`? |
|---|---|---|---|
| Examination as the staff's rule; the sergeant (`D-24`, `D-32`) | A1.8 | `L269` ("the first the state sets") | No. `L269` is listed for `D-5` only |
| The name *el Ensayador* (`D-31`) | A1.4 | `L264` or `L269` | No |
| The gazette, two front pages, no legends (`D-25`, `D-33`) | A1.9 | `L264`/`L269` | No |
| Elias's pledge of his own claims (`D-36`) | A1.5 | `L289` or `L264` | No |
| The flood and the boats (`D-34`) | A2.6 | `L278` ("sits there through the flood of January 1850") | No |
| Abigail in the flood and on the night of the oath (`D-35`) | A2.6, A3.1 | `L298` | No. `CR-111` §B does not list `L298` either |
| The crowd calls him up (`D-28`); the oath itself (`D-12`) | A3.1 | `L280` | `D-12` is in the range "`D-9`–`D-13`" but the oath is not named; `D-28` absent |
| Pico's answer (`D-26`) | A2.3 | `L280` | No |
| The charge answered, Castro's testimony (`D-15`) and the cost of Quiroz's paper (`D-8`) | A2.1, A3.4 | `L257` ("a charge he can answer but never erase") or `L280`/`L282` | No |
| Frémont and Las Mariposas (A5) | A5 | none named | No. `CR-110` §B says: "Las Mariposas (F7, `D-27`) … need a home; both wait on CR-109" |

`## E` has the same gap:
- `C-1847-LONDON-DEBT` does not carry the personal pledge of `D-36`, which is a guarantee in the sense of AGENTS.md.
- `C-1852-SUPERINTENDENT` (in the ledger, holder `CT-ELIAS`) is not listed, though A4.3–A4.5 give it a mover, a ratifying vote and "a servant's office".
- `C-1851-CA-TREATIES` and `C-1847-QUERETARO` are "entrenched" by A4.3 and are not listed.
- Registry: `CT-PASTOR-DAUGHTER` (Abigail: the mission's list, the night of the oath) and `CT-PASTOR` (the mission feeds the flooded) gain scenes and are missing. `CT-ELIAS`'s note lacks the name, the flood, the pledge and the oath night. `CT-BRIGHAM-YOUNG` is used once (A1.4) as background.

**Proposed fix.** Rewrite `## B` line by line from the table above. Give A5 a home (I suggest one sentence at `L282` or `L358`, where the register opens in 1852) and tell `CR-110`. Add the four ledger IDs and the two registry IDs to `## E`.

### B2. Who is a "resident" for the licence

**Problem.** Three passages disagree.
- A1.3 and `D-4`: "A resident, a registered man who has lived six months in the Republic, pays $2 a month; the seasonal man and the newcomer pay $4."
- A4.2: "most Chinese, who mean to go home, file no first paper and pay the nonresident licence (`L264`)."
- A2.1: the meetings "demand $20 a month from every foreigner who has not declared", and "the Sonorans already pay the double licence".

Under A1.3 a Chinese or Sonoran miner registered for six months is a resident and pays $2, with or without a first paper. Under A4.2 the test is the declaration. Canon says only "$2 monthly licenses for residents and $4 for nonresident foreigners" (`L264`). The integrator cannot write `L264` until this is one rule, and the answer changes the "labour half" argument of A4.2 and the 1853 bill.

**Proposed fix.** Choose. Either residence is six months on the landing paper for everyone (then strike "and pay the nonresident licence" in A4.2 and say the Chinese pay $2 after six months, which strengthens "no race rule"), or residence requires a declaration of intention (then `D-4` must say so, and A1.3's "newcomer" becomes "the man who has not declared"). The author should decide; it is a real choice about the Chinese.

## 3. Substantive

### S1. "Silent on the floor" contradicts approved canon and the draft's own convention

A0.4: "on the floor of an assembly he is silent, and other men carry it." Set piece 5: "The floor at Monterey (1852; Elias silent)."
Against: `L292` [APPROVED — CR-035]: "Elias reads the article to the delegates and proposes the same arrangement for gold". And A4.2: "The American delegates ask for one year. Elias holds two", and A4.3: the delegate "lost it to Elias a week earlier".
`CR-111` states the rule more carefully: "He does not carry an assembly by speaking to it" (§A0, rule 5). The draft never says whether Elias is a delegate in 1852.
**Fix.** Use `CR-111`'s wording in A0.4. Say in A4.1 in what capacity he is at Monterey (Director heard by the convention, not a member, would fit `L292`). Say who holds two years on the floor for him. If "silent" is meant literally, it is a canon tension with `L292` and belongs under `## Canon tensions`.

### S2. "Only twice before a crowd" contradicts A2.6 and A4.4

A0.4: "Elias stands before a crowd only twice: once when he is called (A3.1), and once when he has to ask (A4.4)."
A2.6: "He names every boat's steersman to the crowd… It is his one proof in a catastrophe, before a crowd". A4.4 is itself a summer of speeches.
**Fix.** "Three times in these years", or drop the count.

### S3. Two books are both called "the register"

A1.2 heading: "The claim is on the register" (1849). A2.2: Caleb "rides in with the district recorder and the register" (1850). But revision 4's note says "No Land Fund or register before 1852", A2.6 says of January 1850 "It is the register's habit before the register", and canon has "a public register, kept from 1852 by the Superintendency" (`L285`). `CR-108` §A8 calls the 1852 body "the Land and Claims Register".
A reader, and the integrator, cannot tell the district recorders' claim books of 1849 from the Register of 1852.
**Fix.** Name the 1849 thing (the recorder's book, the claim book) and keep "the register" for 1852. Say in one clause that the claim books pass into the Register in 1852.

### S4. The paid fire companies cross the draft's own line

A1.1 (`D-17`): "what the Republic specially charters or pays for… has no colour line; what men build for themselves is theirs". `CR-037` E7 in canon: "what the Crown charters, funds or licenses".
A3.2: "the city pays them for each fire answered and for their engines… Broderick… has his company's engine paid for".
An engine bought with public money is funding. By `D-17`'s own test the companies are then on the public side and cannot choose their members.
**Fix.** Either pay for service only and drop "and for their engines" (Broderick's win becomes a contract), or state that a fee for a service rendered is not funding and accept that this is a looser rule than E7.

### S5. The miners' "true argument" has no evidence inside the story

A0.3 and A4.3: the delegates argue that "in the Union their claims would rest on a camp's custom on federal land". That is true of our history. In this timeline there is no American gold country in 1852 for them to point to.
**Fix.** Give them evidence they could have: the federal lead-mine leasing in Illinois and Wisconsin, the mineral reservations on Lake Superior in the 1840s, Congress's silence. Or let the Chronicler make the comparison and let the delegates argue only from what they hold.

### S6. What `CR-112` asks of this draft and has not received

- **The language rule.** `CR-112` §B: "`CR-109` also owns the register, and gains the rule of `D-10` (a conveyance is executed in the grantor's own language) at canon's 'the entry is the title'." `CR-112` A7.4: "the register of 1852 records no conveyance of land unless it is executed before the recorder in the grantor's own language, Spanish or English." Revision 7 has no such rule. Nothing in it conflicts, but A4.2 is the place for it. Note the edge cases this draft creates: Sutter (German) sells to the Land Fund under A2.4, and Quiroz's sale at the 1852 register (A3.4) is in Spanish, which fits.
- **Castro's death.** `D-20`: "the month and cause of death `MODEL`". `CR-112` `D-3` (APPROVED): "February 1860, of illness, at Monterey, in office; buried at Carmel". `CR-112` §B: "`CR-109` `D-20`… is filled here and should point here." Also `MODEL` is the wrong label for a plot fact.
- **Soscol.** A4.2 promises "patents for the old grants within months". `CR-112` A7.3 has the register hold the President's own Soscol "void as a grant", settled by an act. Not a contradiction, but A4.2 and A4.7 ("a President who chose to work with Elias") should not read as if Vallejo simply got his patent. One clause.
- **Alvarado.** `CR-112` seats him on the Council of State from 1852 and makes him *el Padrino* from 1848. A4.5 names only Elias on the Council; A1.10 has the Californios see "the Alvarado of 1836" in Elias. Alvarado is absent from A0.6's cast and from `## E`. Add him to A4.5 in a clause, or say that `CR-112` adds him.

### S7. When the staff's rule starts: 1849, 1852 or 1853

- This draft, A1.8: the rule is written in 1849, and "Only then, with the proof in, does he take the rule for his own".
- `CR-112` A7.2: "From 1848 to 1852 he took the Godfather's letters himself… From 1852 the Superintendency examines (`CR-109` `D-32`)".
- `CR-111` `D-1`: "Rules come from staff, 1853–55".
- This draft, A3.1, among the reasons to swear in May 1851: "careers open by examination (`L282`)", which `L282` dates to 1852.

These can be stages, but the draft does not say so. If Elias owns the rule from 1849–50, a reader will ask why a letter from Alvarado still gets a man a post until 1852.
**Fix.** State in A1.8 that until 1852 the rule covers only those who sign an assay (as `L269` says), and that the Mines office otherwise still appoints on the Director's word. Move "careers open by examination" in A3.1 to a promise for 1852.

### S8. The sergeant's post

A1.8: a sergeant of lancers "asks the Director for a post at the Assay Office" and "sits the examination and fails it". Canon's rule covers signing an assay only (`L269`). A lancer asking to be an assayer is hard to believe; a lancer asking to be a weigher or receiver is not, but then the rule does not reach him.
**Fix.** Have the staff insist that whoever signs the weight at the window is examined too. That also makes it their rule in a visible way.

### S9. The gazette after 1852

This draft: a quarterly of the Mines office, printing receipts and names (A1.9). `CR-112` A7.2: "the register and the gazette he built showed him, month by month, that name on more and more notes." `CR-111` §A3: Caleb and Alvarado "learn of the appointment from the gazette" in 1855. A quarterly of claims and licence receipts shows neither endorsers nor appointments.
**Fix.** One sentence in A4: from 1852 the gazette is the Superintendency's, monthly, and prints the register's entries and public appointments.

### S10. What `CR-110` handed over

- `CR-110` status: "It hands to the unwritten **CR-109** the mining law of Las Mariposas and the Union politics of the 1850s beyond the convention of 1856". Its OPEN list adds the El Paso route. This draft covers 1848–52 and says so only in its title. `## B` answers the Frémont items and is silent on the Union politics.
- A5 adds a rule `CR-110` `D-27` does not have: lodes "only citizens may register". `CR-110` `D-27` says only that "his Sonorans register claims in their own names". This is an improvement, but it is stated in A5 alone. A1.2 says the book is "the same for everyone" and never says lodes are for citizens.
- It also raises a question about Quiroz. `CR-108` §A5.4 makes the trust "Quiroz's only route" under Title VII. After the decree of October 1848 gravels are open "to anyone" (`L262`). A3.4 still calls him "a man who could hold nothing in his own" in 1851–52. The accession men would ask why the trust ran on for three years.

**Fix.** State the placer and lode rule once in A1.2. Say in A3.4 why the quarter stayed in trust (the four claims include lode ground, or Quiroz would not register under a law that taxed his cousins double). Tell `CR-110` in `## B` that the Union politics and El Paso are not taken.

### S11. Stale references to `CR-111`

- "Depends on… `CR-111` (outline, revision 4)". `CR-111` is now a draft, revision 5.
- A1.4: "`CR-111` `C2`". The name is `CR-111` §A6.
- A3.1: "the other life is nearest (`CR-111` A7)". It is §A5.
- "the borrowings of `CR-111` §H". The draft has no §H.
- `H-12` is used for two things: Pico's answer (`D-26`, A2.3) and "he commands nobody in 1851" (A3.2, `D-37`). `CR-111` uses `H-12` for "He has no force of his own".
- `H-28` is Young's coin here (A1.4, `D-37`); in `CR-111` it is "What the margin means" (the narrow vote).
- `H-13` is "the prize not taken" in A2.3 and "given, not taken" in A1.4; in `CR-111` it is the toast turned to Vallejo.

I could not open the list to say which is right. **Fix.** Check every `H-` tag against the list and cite `CR-111` by section.

### S12. The money of 1849 is asserted, not checked, and two of its parts are not connected

A1.6 calls the royalties of the winter of 1848–49 "free". But `CR-108` §A5.7 pledges "all future revenues… from mines", and the coupon of 1 July 1849 must be found from the receipts of January–June 1849. In the same months A1.5 has Elias pledge his own claims in case "the customs and the bullion fall short". So the government spends the winter's royalties on arrears while its Director privately insures the coupon. That is good drama and the draft does not notice it: the pledge is what makes the arrears defensible to the agent.
`## D` asks for the workbook check and it has not been run. It also omits the Land Fund's buy-out of Sacramento in 1852 (A2.4), which needs money the Fund may not have in its first year.
**Fix.** Link A1.5 and A1.6 in one sentence. Add the Sacramento buy-out to `## D`. Run the check before integration, or mark `D-21` and `D-11` as depending on it.

### S13. Approved decisions stand on unapproved ones

The summary line lists sixteen decisions as PROPOSED. Several APPROVED ones need them: `D-28` and `D-35` need `D-12` (the oath, its date and place); `D-30` needs `D-13`; `D-29` needs `D-16`; `D-23` and `D-36` need `D-21` and `D-15`. The Status block ("Approved so far: … `D-2`, `D-7`, `D-17`–`D-20` and `D-22`; `T-1` Case B") is also behind the table, which approves `D-23`–`D-37` and `T-2`.
**Fix.** Update the Status block. Ask the author for one word on the PROPOSED set.

## 4. Minor

- **M1.** `D-7`, `D-19` and `D-20` point to "A4.4" for Castro and Marcus. The text is A4.5 since ratification took A4.4. The revision 7 note cites "A4.5" for a borrowing that sits in A4.4.
- **M2.** A2 item 6, the flood of January, is "told first in the year" but numbered last. Renumber.
- **M3.** A0.5 and A3.2: "He is at sea when the Committee hangs men." He is at Honolulu from June to the autumn; the passage takes weeks. "Away" is truer.
- **M4.** A3.2 says both that he "could not have stopped it if he were not" away and that his standing "does not hold in San Francisco without him". Pick the one the failed proof needs.
- **M5.** A2.3: "Los Angeles keeps… Pico's southern administration". After 1850 Pico is "a private man" (`CR-112` A7.4). Write "the southern civil administration".
- **M6.** A1.1: an Act of 1849 says "general incorporation does not move a body to the public side". The General Incorporation Act is of 1852 (`CR-108` §A8).
- **M7.** A1.3, A4.1: "county" and "district" are used for the same units in 1849–52. Choose one before 1852.
- **M8.** "Merge order" names three CRs; the order is now five. "Drafted on `draft/cr-109`": the file is on `draft/cr-112`.
- **M9.** OPEN: "Vallejo's term and re-election before 1855" is partly answered by `CR-112` `D-8` (President 1850–1867). Point to it.
- **M10.** `## Canon tensions` and `## Fact changes` have lost the template's `(machine-read)` comments. Preflight still passes.
- **M11.** Recurring unnamed roles will need names or a firm decision to stay nameless when scenes are drafted: the mining-county delegate (A4.2, A4.3, set piece 5), the chief assayer, the bondholders' agent, the sergeant. None breaks "no new characters" now. The delegate is closest: he resists, loses, moves the motion and has a line.
- **M12.** A3.1: Elias "says the fiddlers are paid until morning". By whom? If by him, the accession men have a charge of treating voters a year before he asks for votes. One word settles it.
- **M13.** A3.1 and `L298`: Silas is born "late in 1851", so on 31 May Abigail very likely knows she is pregnant. The scene should decide whether she does. It changes what "the other life is nearest" means.
- **M14.** Marcus resigns a United States commission months after Benton's side called his brother "a renegade dragoon" in Washington (`CR-108` `D-22`). The draft gives him no cost for it. A clause would do.
- **M15.** A3.4: Castro testifies; Alvarado and Pico, the other two who were told, are not said to be called. A reader will ask.
- **M16.** Sources: the handkerchief is attributed to "J. D. Borthwick at Angel's Camp, 1852". The page cited gives the handkerchief to Luzena Wilson and the patch to Colton (see §5).

## 5. Historical spot-checks

"Scan" means the book scans under `/home/claude/books`; "web" means a page fetched today; "known" means I rely on general knowledge and did not re-fetch.

| # | Claim (*Hist.*) | Where | Result |
|---|---|---|---|
| 1 | No federal mining law until the Act of 26 July 1866 | A0.3 | Confirmed (known) |
| 2 | Pico's paternal grandmother, María Jacinta Vastida, listed as *mulata* in the census of 1790 | A1.1 | Confirmed (scan, Salomon: "married Maria Jacinta Vastida, listed as mulata in the 1790 census") |
| 3 | Convention of 1849 gave the vote to white men only; testimony barred in 1850 | A1.1 | Confirmed (known). The 1850 act also barred Indian testimony |
| 4 | Dust at about $16 an ounce in San Francisco in 1848 against $18 or more in the East | A1.4 | Confirmed in substance (known); the draft's own `VERIFY` on 1849 stands |
| 5 | Young has dust coined in the winter of 1848–49 and promises no note without dust behind it | A1.4 | Confirmed (scan, Turner ch. 7: coins "during the 1848–49 winter"; "not put a dollar into circulation without the dust is deposited") |
| 6 | Houston "was said to have risked his own credit"; Haley, preface | A1.5 | Confirmed (scan: "hazarding even his personal credit to shore up that of his country", put as a question) |
| 7 | Houston furloughs the army in 1837 | A1.6 | Confirmed (scan, Haley: furlough by companies, May 1837). "With its pay intact" not found |
| 8 | Foreign Miners' Tax Act, April 1850, $20 a month | A2.1 | Confirmed (known). The Western Mining History page the draft cites says June; the Act is of April |
| 9 | Sonora, July 1850: resolutions; almost half the town gone | A2.2 | Confirmed (web: "By September Sonora had lost almost half its population") |
| 10 | Cattle boom of the southern ranchos | A2.3 | Confirmed (known; Rosenus scan dates the fall in prices to 1856) |
| 11 | Squatters' riot, 14–15 August 1850 | A2.4 | Confirmed (web, the 1851 sketch: conflict on 14 August, four killed) |
| 12 | Flood: storm from the evening of 8 January 1850, four-fifths under water on the 9th, boats, a dry knoll | A2.6 | Confirmed (web, the 1851 sketch, word for word) |
| 13 | Sutter's Fort as dry ground and refuge in the flood | A2.6 | **Not found** in the sketch the draft cites; it names only "the knoll on the public square near Tenth Street". Check the *Alta* or mark the fort as this CR's |
| 14 | Bonaparte at the theatre in Lyons, October 1799; Dwyer ch. 20 | A3.1 | Confirmed (scan: 13 October 1799, at the back of his box until the crowd chanted) |
| 15 | A handkerchief on the arm marks the man who dances the lady's part | A3.1 | Confirmed, **attribution wrong** (web: Luzena Wilson for the handkerchief; the patch on that page is Colton's, not Borthwick's) |
| 16 | Committee of Vigilance of 1851: four hanged, June–August | A3.2 | Confirmed (known: Jenkins, Stuart, Whittaker and McKenzie) |
| 17 | Broderick foreman of Empire Engine Co. No. 1 (1850); the great fires of 1849–51 | A3.2 | Confirmed (known) |
| 18 | Credit-ticket system; the Chinese question of 1852 racial as well as about labour | A4.2 | Confirmed (known) |
| 19 | The council of December 1847; the resister puts Young's name to the people; Turner ch. 6 | A4.3 | Confirmed (scan: Orson Pratt "introduced the proposal he had so bitterly resisted", 27 December 1847) |
| 20 | Castro in California 1848–53, then Baja California; killed February 1860 | A4.5 | Consistent with `CR-112`'s summary of Miller and Bancroft; I did not locate the passage in the scans |
| 21 | Ordinances of 1783, Title VII, Art. 1: mines for subjects, not unnaturalized foreigners | A5 | Confirmed (known) |

None wrong. One not found (13), one misattributed (15), one cited page inaccurate on a date the draft itself has right (8).

## 6. Integration readiness

### (a) Storyline passages to rewrite or extend

| Line | What changes | Covered by `## B`? |
|---|---|---|
| `L232` | The OPEN on franchise and naturalization closes | Yes |
| `L257` | Where the charge is answered in 1851–52 | **No** |
| `L262` | Landing paper by land, tied to the licence | Yes |
| `L264` | Claim book; resident defined (after B2); half the licences to the county; the $20 defeated; Quiroz's paper and its cost | Partly (cost missing) |
| `L269` | Stamped ingot; discount; the staff's rule and the sergeant; the name; the gazette | Partly (`D-5` only) |
| `L274`, `L276` | Made Californians; OPEN on claim procedures narrowed | Yes |
| `L278` | The boats in the flood | **No** |
| `L280` | War damages; chair declined; Vallejo second; Pico's answer; cattle; Sonora; Occupancy Act; the oath and the crowd; Elias away; the police | Partly (oath, crowd, Pico's answer not named; `D-27` is placed at `L282`) |
| `L282`, `L351` | Convention on the 1851 roll; terms; ratification | Yes. **Caution:** the ledger quotes both lines verbatim (`C-1852-CONSTITUTION`, `C-1852-SUPERINTENDENT`); add sentences, do not reword the quoted ones, or change the ledger in the same commit |
| `L285` | Licence commissioner in 1850; police patrols | Yes |
| `L289` | The personal pledge of 1849 | **No** |
| `L292` | Only if S1 is resolved against canon | Not needed otherwise |
| `L298`, `L300` | Abigail's two scenes; June 1851 | **No** |
| `L349` | As `L280` | Yes |
| `L353`, `L385` | Castro; Marcus; `T-1` | Yes |
| `L358` | Sacramento as pattern; passage-debt rule; Las Mariposas confirmed | Partly (Frémont missing) |
| `L383`, `L392`, `L662` | Standing charge to 1859; police board as seed; Broderick's engine | Yes |
| Unresolved list, items 5, 6, 7 (`L2160`–`L2165`) | "how the debt is serviced before the first royalties"; "citizenship/franchise" | **No** (`CR-108` §B lists them for itself) |
| Header summary, coverage comment, `change_requests.json`, AGENTS.md "Current canon" | New CR entry | Generic; not listed |

### (b) Lines two drafts would both rewrite, and the order

| Line | Drafts | Order |
|---|---|---|
| `L232` | 108 narrows the OPEN (service route); 109 closes it | 108, then 109 |
| `L264` | 108 (Quiroz, the $4 as half a pledge); 109 (the $20, residents) | 108, then 109 |
| `L247`, `L257` | 108, 110, 112; 109 if the charge is answered there | 108, 110, 109, 112 |
| `L269` | 109; 111 touches the staff's rules of 1853–55 nearby | 109, then 111 |
| `L276`, `L282`, `L292` | 108 §B: "close the `[OPEN]` markers with the background record in §A8"; 109 narrows `L276` and adds ratification to `L282`; 112 adds Alvarado's seat | 108, 109, 112. Agree who rewrites the `L276` OPEN |
| `L280` | 109 (most of it); 108 (Sutter's titles); 112 (Pico after 1850, *el Padrino*) | 108, 109, 112 |
| `L285` | 108 (Upper Mokelumne, Caleb's police); 109 (commissioner, patrols); 112 (language rule at "the entry is the title") | 108, 109, 112 |
| `L353` and §8 | 109 puts Castro's death at `L353`/`L385`; 112 puts it in §8 with the last meeting | 109 states the office and year; 112 writes the death once, in §8 |
| `L358` | 109; 110's Las Mariposas if housed here | 110's text, placed by 109 |
| `L392` | 109 (one clause); 111 (the whole paragraph) | 109, then 111 |

The stated order 108 → 110 → 109 → 111 → 112 is right for every line.

### (c) What waits on what

- 109 cannot go before 108: Quiroz's name and paper, the deed, the hairline, the service route, the capitalized year and the first coupon are all 108's.
- 109 cannot go before 110: Carson's letter on the day of the pardon (A1.7), Las Mariposas (A5).
- 110 is incomplete without 109: its Las Mariposas text has no home until 109 names one (B1).
- 111 cites 109 by section (A1.4, A1.9, A2.3, A2.6, A3.1, A3.2). If S2 or M2 renumber anything, 111 must follow.
- 112 cites 109 `D-20`, `D-26`, `D-27`, `D-32`, §A1.7, §A1.8 and expects the language rule and the pointer on Castro (S6). Either 109 revision 8 carries them or the integrator adds them at 112.

Because five drafts meet on `L280`–`L285`, integrate the five in one sitting on one branch.

### (d) Decisions that still need the author

1. **B2:** the licence and the Chinese.
2. **The PROPOSED set** (`D-1`, `D-3`–`D-6`, `D-8`–`D-16`, `D-21`): none looks risky, but half the approved decisions rest on them (S13).
3. **S1:** in what capacity Elias is at the convention.
4. **S4:** whether public money for a fire engine is funding.
5. **`ST-1`, `ST-2`, `ST-5`–`ST-8`.** The draft says they are "not applied" and does not say what they are. They are not in its OPEN list. From the draft alone I see no hole that looks like an unanswered strategic question: the wins have costs, the minority keeps its charge, Elias fails once. But a CR should not go to integration with six points open in a file its reader cannot see. List each in OPEN with one line, or record the author's decision to drop them. The same for `ST-4`: "the review's two options there stay open".
6. **OPEN items in the draft.** Native citizenship is the only one that touches what is being integrated: `D-2` says "no colour or race bar" and A3.3 says the nations' members "are not the Republic's citizens". The Mexican-era Native citizens are left unregistered. That can stay OPEN if `L232`'s marker is narrowed, not removed.
7. **M13:** whether Abigail knows on 31 May.

### (e) Ledger, registry and facts the draft does not list

- Ledger: `C-1852-SUPERINTENDENT`; `C-1851-CA-TREATIES` and `C-1847-QUERETARO` (entrenched in 1852); the pledge of `D-36` under `C-1847-LONDON-DEBT`; a decision whether the Naturalization Act, the Occupancy Act and the amnesty of 1852 are commitments (I think the first is a condition of `C-1846-FOUNDING`, as listed, and the other two need no entry).
- Registry and character bible: `CT-PASTOR-DAUGHTER`, `CT-PASTOR`; `CT-ALVARADO` if S6 is taken; fuller `CT-ELIAS`. `CT-MARCUS-I` must lose "possibly his brother" and "proposed West Point background remain open" (the draft says so). `CT-CASTRO` gains his whole later life between this draft and `CR-112`; write it once.
- `canon_facts.toml`: "none" is defensible, since nothing tracked changes. I would still add facts for the things five drafts now lean on, so the linter guards them: the oath on 31 May 1851; two years' residence; Castro's death in 1860 (with `CR-112`'s month); Marcus's landing in 1849. The author's call.
- `historical_background.md`: add the flood, the dances and the models (Sources has them; `## B` does not).

### (f) Size

Medium to large. About twenty storyline lines in §4–§8 are touched, a dozen substantially, and six or seven new paragraphs are needed (the Act of 1849, Sonora, the oath, the flood, the convention's bargain and ratification, Frémont). I estimate 1,500–2,500 words of synopsis, 5–7 ledger edits, 12 registry and bible notes, 10 background items, one register entry, the AGENTS.md paragraph, and the workbook check of `## D`. Alone, a long day. With the four siblings on the same lines, plan the five together and expect two days including preflight.

## 7. What works

- **The costs are real.** Quiroz's paper wins the vote and roots the charge. The amnestied merchants become the Committee of 1856. The sergeant is lost. This is what the author asked for and it holds.
- **The book at Sonora** is the best scene: two entries in one hand, the idea credited to another man, and the meeting turned by the claim-holders and the posse, not by the sentence.
- **The flood** gives Elias a proof with no figure in it, and pays off sixteen months later when he names the roofs.
- **Castro** is believed because he does not like him. It is economical and it survives into `CR-112` unchanged.
- **The examination as somebody else's rule** answers the author's point about the young Elias and makes a later theme begin as an accident.
- **Frémont set beside the crowd in silence** is the right length.

**Over-explained or repeated.** "From the surplus after the coupon, over the bondholders' agent's protest" appears six times. "On Elias's figures" five. The labelled trio "What it costs / What it wins / What it starts" turns scenes into forms; A2.6's "What it is for" and A4.4's "Why a vote, and why now" explain what the events already show. Superlatives collide: "the one time", "only twice", "the first time he asks strangers for anything", "the Republic's first friend among the newcomers' leaders".

**Where a reader loses the thread.** A1 is ten items of institutions before the first scene; the ingot (set piece 1) should lead. 1850 is told out of order. Vallejo's arc is the emotional spine of the movement (pardon, asked second, the crowd, hesitation) and is spread over four sections with no moment of his own; he has no set piece in which he is the subject. And it is not always clear who governs: "the government", "Vallejo's government" and "on Elias's figures" alternate without saying who signs.
