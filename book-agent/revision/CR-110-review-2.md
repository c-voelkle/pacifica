# CR-110, revision 7 — fresh-context review

**Access and conduct.** I read the candidate (`/home/claude/review-inputs/CR-110.md`, revision 7, all 365 lines), `AGENTS.md`, `CR-TEMPLATE.md`, every storyline line the candidate cites and its neighbours in `master_storyline.md` (as checked out on `draft/cr-112`), `canon_facts.toml`, `character_registry.json`, the ledger IDs it names, the cited rows of `CR-066`, `CR-068`, `CR-068-lincoln-career.md`, `CR-107` and `CR-061`, and the sibling drafts `CR-108` (revision 16), `CR-109` (revision 7), `CR-111` (revision 5) and `CR-112` (revision 3). I read no `-review` or `-outline` file and nothing under `outputs/sessions/`. History was spot-checked in the reference scans (Miller, Rosenus, Bancroft V, by grep only) and on the web. I ran `preflight.py --draft` on the candidate (0 errors, 1 expected warning). I changed, moved and deleted nothing; this file is my only output.

## 1. Summary

**Verdict: not ready to integrate as it stands. Three blockers, all repairable in the text without reopening the design.** No protected intent is touched. No invented named character is added. Every storyline anchor (`L174` to `L960`) sits on the cited line and carries the quoted phrase.

The design is sound and the Carson thread is the best thing in it. The problems are of two kinds.

- **What approval missed.** Frémont's railroad (A2.4) is taken from history without asking where Memphis, Texas and El Paso lie in canon. And nobody has said what Frémont's "fortune" is once the gold is the Republic's.
- **What the siblings made stale.** The draft still calls `CR-109` unwritten and `CR-108` revision 8. It hands work to `CR-109` and `CR-061` that neither takes. Alvarado now dies in January 1862 and Soscol is voided beside the Sobrante; A0.4, A1.3 and `D-24` have not caught up.

## 2. Blockers

### B1. The railroad of 1866–1873 ignores canon's map and canon's war (A2.4, `D-40`)

**Problem.** A2.4 keeps the historical company and its paper:

> "Frémont mortgages his surface title and his claims at Las Mariposas to float a southern railroad from Memphis toward the Pacific, whose bonds are sold in Paris (*Hist.*: the Memphis, El Paso and Pacific, its Texas charter and land grant, and its bonds placed in France)."

In canon Texas is not in the Union, and the two countries the line must cross are at war in the middle of the story:

- `L646`: "The Union holds Tennessee and the Mississippi corridor from Memphis to Vicksburg. The Confederacy holds Port Hudson, New Orleans, Mobile ... Galveston and the Texas coast".
- `L742`: "Confederate El Paso, across the river".
- `L744`: "Richmond's Mississippi tolls and fugitive raids into Union Tennessee give Grant a popular cause; elected in 1868, he attacks in July 1870 ... Pacifica sends a Gulf squadron ... and closes its Pacific ports to Union shipping."
- `L746`: "Pacifica guarantees Confederate independence."
- `L763`: "The association treaties of 1871–1872 extend the travel-paper controls that have closed the Texas line since 1863 to the railway and the Gulf ports."
- `L812`: by 1876 a regiment goes "by rail from New Orleans across Texas and up the valley" to Mare Island.

So the draft has a Union major-general, the man who freed Missouri's slaves in 1861, holding a charter and land grant from a Confederate state, for a line that starts in the Union, in the years Grant invades the Confederacy and Pacifica shuts its ports to Union ships. A2.4 also has the register offer him "the connection the Sunset articles promised Richmond" (`L543`). That connection is the Confederacy's, and canon builds it from New Orleans.

The draft sees a corner of this and parks it: "For CR-109 or a Book II CR: the status of El Paso and the southern route the railroad claims" (`## Decisions`, OPEN). It is not a detail. The author's own test for keeping history was "unless there is some concrete counterfactual reason (an event that would not likely have occured in the Pacifica timeline)". This is one.

**Proposed fix.** Keep the shape (he asks first; the register offers running rights; Paris prints the application as a grant; the one published line; the sentence of May 1873). Re-found the company in three sentences:

1. Say whose charter it is. Either the pre-war Texas charter of the 1850s, bought up in Paris, with Frémont as the name on the prospectus and not the builder; or a Union line to the Rio Grande compact's frontier by Raton, which needs no Texas at all.
2. Let July 1870 kill it. In history the company failed in 1870. In canon that is the month Grant attacks and Pacifica closes its ports to the Union. The register's line can then be written before the war and read by the Paris court after it.
3. Drop "the connection the Sunset articles promised Richmond" or state that the application asked to share Richmond's connection and why Monterey could not grant a Union company that.

Add the result as a canon tension (it touches `L543`, `L744`, `L763`), and move the OPEN item out of "a Book II CR".

### B2. Nobody says what Frémont's fortune is (F7, F8, A2.3, A2.4 against `D-27` and `CR-109` §A5)

**Problem.** Four rounds rest on a rich Frémont:

- F7: "He works it with Sonoran miners on shares and hands them the keys to his trunks to take their own share"; board after: "he owes the founder's ledger his fortune".
- F8: "His Pacifican fortune is a campaign charge against him, 'Thorne's tenant', near enough true to stick".
- A2.3: "It holds the surface rent and Frémont's share of his claims in escrow".
- A2.4: "Frémont mortgages his surface title and his claims at Las Mariposas to float a southern railroad".

The draft's own `D-27` takes the gold away:

> "the 1852 confirmation gives Frémont the surface with fixed bounds (no floating grant); the gold is the Republic's; ... his Sonorans register claims in their own names, and he takes compensation for surface damage and holds a few claims of his own."

`CR-109` §A5, written afterwards, takes away the lodes as well:

> "the quartz lodes, which under the Ordinances of 1783 only citizens may register ... are registered by men who swore the oath he would not. He takes compensation for surface damage and holds a few placer claims of his own under licence".

and its Impact notes add: "*what Las Mariposas is worth under the mining law* stays `MODEL` and unanswered here".

So F7 contradicts `D-27` inside the same file (miners "on shares" against claims "in their own names"). And a man with surface compensation and a few placer claims has no fortune to be charged with in 1856, little to hold in escrow in 1861, and nothing a Paris house would lend a railroad on in 1866. Historically the estate's value was its quartz lodes.

**Proposed fix.** Decide the source of the money and state it once, in F7:

- *Option A (smaller change).* The fortune is rent. Every citizen's lode on forty-four thousand acres of the Mother Lode pays him for surface, water, timber and mill sites, and the towns stand on his ground. Then "Thorne's tenant" is exact and bitter in the other direction: he is the landlord of the Republic's miners and cannot mine. The escrow holds rent. The mortgage is on the surface title.
- *Option B.* The Sonorans' shares are a private contract beside their registered claims, and stop when the placers give out; by 1856 the "fortune" is mostly reputation. Then F8's charge and A2.4's mortgage must be cut down to match.

Either way, change "on shares" in F7 to agree with `D-27`, and give `CR-109` one line so both files say the same thing. `D-11`'s status ("the mining law and Frémont's entry OPEN for CR-109") is stale: `CR-109` §A5 has answered the entry.

### B3. The draft's handoffs point at CRs that do not take them

**Problem.** The status block and three sections still describe the world of 8 December.

- Status: "It hands to the unwritten **CR-109** the mining law of Las Mariposas and the Union politics of the 1850s beyond the convention of 1856, and to **CR-061** the check on Frémont's department of 1861."
- `## B`: "§5–§7 (the 1850s): Las Mariposas (F7, `D-27`) and the convention of 1856 (F8, Benton's choice) need a home; both wait on CR-109."
- A2.3: "(`D-34`, PROPOSED; for CR-109 and CR-061)".

What has happened since:

- `CR-109` exists (revision 7). Its title is "(1848–1852)". It has no 1856, no Union politics and no line in its Impact notes for Frémont or Las Mariposas. On the escrow it says: "the wartime escrow (`CR-110` D-34) is deferred to `CR-061`."
- `CR-061` is approved and integrated (`AGENTS.md`: "CR-059 to CR-065 and CR-067 to CR-070 ... integrated the same day"). Nothing can be deferred to it.

So F8 (1856), F9's department (`D-33`), the wartime escrow (`D-34`) and the 1852 confirmation of Las Mariposas have no owner. If CR-110 is integrated as written, four approved decisions reach no storyline line, and `AGENTS.md` forbids calling that integrated.

**Proposed fix.** CR-110 takes them itself. Name the lines (see §6a): the 1852 confirmation beside the register at `L285`; 1856 in §8 near `L394`–`L422`; the department and the escrow in §9 near `L466`–`L479`. Close `D-33`'s check now: the Western Department of 3 July 1861 did include New Mexico (§5, row 17), and canon's §10 names no Union department that contradicts it. Rewrite the status block: `CR-108` is revision 16, `CR-109` is written, the merge order has five members, and preflight on this branch gives one warning, not three.

## 3. Substantive

### S1. A1.3 needs Soscol (your question ii)

- CR-110 A1.3: "In 1852 the same register confirms the one grant ... and voids the other. Both rulings turn on the grantor's power, not on the grantee: in 1844 a governor granting land as his office allowed, in 1845 a governor paying for soldiers."
- `CR-112` §A7.3: "the register holds Soscol void as a grant, in the same term as the Sobrante. The Assembly then settles it by act: Vallejo conveys the Benicia townsite and the arsenal ground to the Republic and receives a new title to the rest as a purchase for what he paid. Sutter gets no such act. The reasons given are that Vallejo paid before the rising and Sutter was paid for marching in it; the reason not given is that Vallejo is President."

Three things follow.

1. **"The two rulings" are now three, and an act.** A1.3, A1.1, F7, set piece 9 and `D-38` all say two.
2. **The contrast by year no longer works.** Soscol was executed on 15 March 1843 and deeded in 1844 (Rosenus, confirmed). A sale-grant of 1844 is void. The line is gift against sale, not 1844 against 1845.
3. **"Not on the grantee" is now true of the register and false of the Republic.** The register treats Sutter and the President alike. The Assembly does not.

**Does "the reader cannot be sure he is wrong" still hold?** Yes, and it is stronger. But the ground of Sutter's suspicion has moved. In CR-110 he reads Las Mariposas against the Sobrante as "the godfather's revenge by statute". After `CR-112`, Alvarado takes his seat on the Council of State in 1852, the year of the ruling, and the President gets an act that Sutter does not. A1.3 should say so in one sentence. A1.5 gains its point as well: what Sutter petitions for until 1880 is an act like Vallejo's. `CR-108` §A7.3 needs the same sentence.

### S2. Alvarado as Solon, Vallejo as Poplicola: the sentences that no longer fit (your question iii)

`CR-112` says of CR-110 "Nothing in it changes". The decision stands. The wording does not.

| CR-110 | `CR-112` | What to do |
|---|---|---|
| A0.4: Alvarado "lives to see his godson govern through the constitution he made." | §A7.2: dies at San Pablo in January 1862, aged fifty-two, "in the eighth month of the Protectorship". He sees a First Minister, a Chancellor and seven months of a Protector | Replace "lives to see" with what he does: speaks against the grant in May 1861, is not heeded, writes one letter, dies |
| A0.4: Solon "in old age watches his kinsman Pisistratus take power ... and then advises the tyrant" | §A7.2.4, "The Solon act": the speech at Sacramento, Vallejo's answer, the letter ("do not send for it. Go and ask them yourself") | CR-110 gives the Plutarch and not the scene. Cite `CR-112` `D-27`/`D-36`. Note that Alvarado is not old |
| A0.4: Solon "leaves Athens for ten years" | San Pablo, 1855–61, after the ruin of February 1855 under "his godson's rule" | The exile now has a cause the Chronicler must handle: Solon left by choice; Alvarado was bankrupted by the kinsman |
| A0.4: Vallejo "holds the chair while the founder holds the power" | §A7.3: leaves the presidency in 1867 by his own choice, names no successor; lays the Council's request before the houses in 1861 | These are Poplicola's two acts (lowering the fasces, the appeal to the people). CR-110 has neither |
| A0.4, the misfit: "Vallejo's Sonoma was stripped by others in 1846 (`CR-108` A4), not pulled down by his own hand" | §A7.3: "The herds of 1846 he is paid for, in instalments, under the war-damages act of 1849 (`CR-109` §A1.7)". And he keeps Soscol by an act passed while he is President | The misfit is no longer the stripped house. It is that Poplicola pulled his house down and died poor, and Vallejo kept his land by statute. Better, and unused |
| A0.4: "The mapping is thinner on Poplicola's side, and the essay keeps it so" | As above | No longer true; rewrite |

Nothing in CR-110 implies that Alvarado lives past 1862 in so many words, and F7, A0.5 and `## B` are compatible with his death. `## B`'s character note for `CT-ALVARADO` ("the sale of Las Mariposas; Solon") should add the speech and the death.

### S3. `D-24` puts the Solon essay in the wrong year, and in a crowded one

`D-24`: "The Solon–Poplicola essay sits in the chapter of 1855–56, when Vallejo names Elias First Minister ... it prefigures the Protectorship of 1861 without saying so and stays clear of the Frémont Comparison."

- After `CR-112`, late 1855 is eight months after Alvarado's ruin, and the Solon act is in May 1861. An essay at 1855 that may not speak of 1861 cannot use its own best evidence. An essay that does speak of 1861 is a forward flash, and `CR-108` `D-25` calls Olompali's "the novel's only forward flash".
- `CR-111` §A3.6 places its own essay in the same stretch: "One short essay, placed where Elias takes the Chancellor's office" (late 1856). The 1856 bridge (A5) and Peirce's interchapter of 1856 are there too. That is two essays, a bridge and an interchapter in about a year of story.
- A0.6.7 says the strand "adds four essays and one bridge to Book I". With `CR-111`'s there are five, and the fourth of CR-110's is `CR-068 M16`, which this CR does not add.

**For the author.** Three places are available: (a) 1855–56 as approved, accepting the limits above; (b) January 1862, at Alvarado's funeral, which is two months after the Frémont Comparison and so breaks `D-24`'s second aim; (c) 1867, when Vallejo lays the presidency down in the first years of the Providentorship. Option (c) has both men's defining acts behind it, sits six years from the Frémont essay and five from `M16`, and makes "who stands in Pisistratus's place" hardest to miss. I recommend (c).

### S4. Carson knows the grave in 1847 and is told it in 1848

- A3.1.2: "He reaches Taos some days after the hanging ... The grave is fresh."
- A3.1.4: "Carson tells the boy what happened, where the Colonel lies".
- A3.1.8: "That is when Maxwell tells Carson which grave is the Frenchman's (`CR-066 EB-23`)", at the reading of the answer in 1848.

He cannot tell Elias in June 1847 where the Colonel lies and learn it a year later. `EB-23` says only "Maxwell told him years ago". **Fix:** Maxwell, the juror, shows him the grave in April 1847, and the letter can then say where it is. In 1848 Maxwell reads the answer and has nothing left to tell. That is harder on Maxwell and better.

### S5. Gavilan: the hour of the meeting (your question iv)

- CR-110 F2: "the Americans withdraw down a road that lets Frémont tell it as his own choice ... On the road the two speak once ... he hands Elias the *Report* and asks to be read what it says he did."
- `CR-112` §A6: "The night of the 9th. The camp is abandoned in the dark and the scouts find it before noon." Then: "Elias is on the east road on the 10th because he wants to count them out. What happens there is `CR-110`'s".

There is no contradiction of fact, and `CR-108` §A4.3 agrees with both. But a passage cannot be read aloud on a road in the dark, and if Elias met the column on the 10th he knew before Castro's scouts did. **Fix in CR-110:** one clause. They meet at first light on the 10th, at the Americans' first camp below the peak (history has Frémont camp a few miles off). Elias is alone or with Caleb. He reports nothing until the scouts do, which fits `CR-112`'s Castro. Also cite `CR-112` for the road ("the east road to the San Joaquin") and use its flagpole in A2.4: the *Memoirs* give the fallen pole, and leave out the road.

Smaller: A2.1 calls Frémont "the stronger man" at Gavilan. `CR-112` gives him sixty against two hundred and guns. He is the stronger nation's man, not the stronger force.

### S6. Las Mariposas: the sale has no line, and two drafts each think the other has it (your question i)

No conflict of fact between F7 and `CR-112` §A7.2.1. The date (10 February), the price, the undertaking and the 1852 ruling agree, and `CR-112` follows CR-110 on the date against Miller's 14th. Three loose ends:

1. **Motive.** F7 gives none. `CR-112` supplies it ("pressed, as he always is. What is new is how he tells it: as a stroke of wit"). F7 should point there, and should not say more than "Elias learns" about how the news reaches him.
2. **The storyline line.** `CR-112`'s Impact notes say: "One clause: Alvarado, who is told of the gold in October 1847, sold the Mariposa that February (`CR-110` F7 has the sale)". CR-110's Impact notes carry no line for the sale of February 1847 at all. Each assumes the other writes it.
3. **"What he sold."** `CR-112` builds its irony on Alvarado learning in October 1847 what he sold. Under CR-110's `D-27` the gold was never the grantee's to sell. What he sold was the surface over it. This is B2 again, seen from Alvarado's side, and whichever option is chosen there should be told to `CR-112`.

Also for both drafts: Frémont leaves the money "against the day he comes back" (F7) a month after signing terms to leave. History has it so; here it deserves half a sentence of his confidence.

### S7. Why do the women of Los Angeles give Jessie a house? (`D-41`)

In history the gift went to the widow of the man who took California for the United States. In the Realm she is the widow of the man who failed to take it, a Union general and a foreigner. The draft keeps the gift as *Hist.* and gives it no Pacifican motive. The same test as B1 applies. A motive is available in the siblings: `CR-109` §A1.10 says "The Americans of 1849 came out to Frémont's California and see a Pathfinder". The American-born women of the city could give it for that. Or she rents, and the papers reach the archive by purchase, as Vallejo's *Documentos* do in `CR-112`. One sentence either way. Note also that her pension is the Union Congress's and she draws it abroad.

### S8. Impact notes miss about half of what the draft changes

Not listed in `## B`, each needing a storyline sentence or clause (§6a gives lines): the sale of February 1847; K6a (Taos, January 1849); the 1852 confirmation and the rulings; the wartime escrow (A2.3); K8's trust at `L545`; Carson's death in May 1868, which is in `CR-066 EB-26` and the registry and nowhere in the storyline; the railroad and the register's line (1866–73); Sutter's death at Hock Farm in June 1880; the *Memoirs* in 1887; the burial of the letter and the Plutarch at `L997`. The note for `L176` should be `L191`, where the volume's contents are. The note for `L249` should say that the line's "The number travels to Monterey with the convention" needs rewording, since `L251` has Larkin bring the convention in June.

### S9. `## Fact changes` and `## E` are thin beside the siblings

- `CR-112` registers its dead with dates and warns that Alvarado's "must not be 'corrected' later". CR-110 fixes four deaths and tracks none: Sutter (June 1880, at Hock Farm, a place that departs from history), Frémont (13 July 1890), Jessie (27 December 1902), Carson (May 1868, at Taos, also a departure of place). None is in `canon_facts.toml`. Jessie's `add_person` has `born` and no `died`.
- Lucien Maxwell reads a letter aloud in a set piece (C6) and has no registry ID. Josefa Carson is the source of the trough. `CR-108` and `CR-112` each list their unregistered historical figures; CR-110 does not (Maxwell, Josefa Carson, Godey, Fuentes, Dayton, Hay, Narciso Beaubien, Pablo Jaramillo, Auffermann, Probst).
- `### New commitments: none` is defensible: an escrow and an unaccepted offer are not ledger instruments. Say so in a line, since A2.3 creates a public undertaking that lasts four years.

### S10. `## Canon tensions` omits three

1. **`CR-107`'s roster (`D-23`).** CR-110 removes an interchapter from an integrated CR. `CR-108` treated its own change to `CR-107` as a tension (`T-9`). The one removed is the 1871–72 Texas–New Orleans rail inspection, anchored on `L763`, the only interchapter in Book I that shows the travel-paper controls. See §6 (Literary).
2. **`L249`**, as in S8.
3. **The railroad**, as in B1.

### S11. Elias's one act in the strand is blank, and has no carrier

A3.1.8: "Elias writes back in 1848 ... what else it says is OPEN ... Whether the answer survives, and how the Chronicler knows of it, is OPEN." A3.1.6 says "there is no post from New Mexico to Monterey". So how does the answer reach Taos in 1848? And across nine rounds and ten beats, this letter is the only thing Elias does to Carson rather than learns about him. It should not go to integration empty. At least fix the carrier (a Santa Fe trader by the Gila; Frémont's own party is the one caravan known to make the journey that winter, in the other direction) and one thing it says.

## 4. Minor

- **M1.** Stale labels: A0.7 "(`D-39`, PROPOSED)", A1.5 "(`D-25`, PROPOSED)", A2.3 "(`D-34`, PROPOSED ...)", and the Revision 6 line "(A2.4, `D-40`–`D-42`, PROPOSED)". The table has all four APPROVED.
- **M2.** "**PROPOSED by the drafter**" lists two items. The text has more: "The railway law of the 1860s is PROPOSED here" (A2.4); Frémont's battalion marching out "under arms" (F5, not in `L238`).
- **M3.** "CR-108 (draft, revision 8, on `draft/cr-108`)". It is revision 16. The section numbers CR-110 cites (A1.1, A2, A4, A5.2, A7.1, A7.3, `D-15`, `D-22`, `D-24`, `D-25`) still match.
- **M4.** A3.1.4 cites "`CR-076-review K9`". A review is not an authority. Cite `L243` alone.
- **M5.** A3.1.4: Carson tells the boy "what the man read them by the fire". In `L176` the boy reads. As written, the letter cannot be the Chronicler's source "for the boy who read Plutarch by the fire" (A0.7).
- **M6.** A3.1.5: "In the Bent house". The two boys hid in a stable or outbuilding elsewhere in the town, not in the governor's house.
- **M7.** A3.1.2: Beale is "paroled and ill" and rides the Gila. `L238` has "Kearny's paroled survivors embark at San Diego". Either he is not paroled or he sails.
- **M8.** F8: Lincoln's 110 votes are called "story assumption ... not separately verified". They are history. The assumption is only that they still happen.
- **M9.** F9 and `D-33`: "to verify" on the department's extent can be struck (§5, row 17).
- **M10.** A2.4: "the Union has no Pacific territory left to give him". Arizona was never Pacific. "No south-western territory".
- **M11.** A2.4 and A5: the *Memoirs* "reach the Republic" in 1887. From 1 August 1887 it is the Realm (`L993`).
- **M12.** A2.4 sources: Chamberlain's *Call of Gold* page gives the French sentence as "a year in prison" from an 1874 newspaper. The draft's five years and 3,000 francs come from the *Gazette des Tribunaux*. Keep the Gazette; note the disagreement.
- **M13.** A2.4: Jessie "moves to Los Angeles" in 1891. In history the couple had lived there since the winter of 1887–88; the house came in 1891.
- **M14.** `L193`: "He reads Lycurgus and Numa until the binding fails". The buried volume is a broken one. Worth using; at least not contradicting.
- **M15.** A1.5: Hock Farm lies inside New Helvetia. `CR-109` §A2.4 has Sutter "paid in 1852 for what he still holds". Say that Hock Farm is kept back from that sale.
- **M16.** A0.5: Frémont's father as "a French émigré of the Revolution". Marked "to verify". Recent biography makes him a French Canadian from Quebec. Do not build the "opposite Frances" on it until checked.
- **M17.** A3.1.2: Washington "early in June". Some accounts put his arrival in late May. Polk saw him on 7 and 14 June. Harmless.
- **M18.** A0.7.1 and A3.1.6: the original is "kept" by Jessie from June to the winter with no carrier in view. Vallejo's mission is not known in Washington in June. One clause.
- **M19.** In the siblings, for their authors: `CR-109` §A1.7 has Vallejo give Elias "the letter and nothing else", but he also brings the *Globe* (`L249`, CR-110 A3.1.7). `CR-111` §A3.6 says "The Comparison with Lincoln is `CR-110`'s"; it is `CR-068`'s. `CR-112`'s registry notes still say "the hill at Cahuenga" and "the eve of Cahuenga" for February 1845.
- **M20.** Usage check (your question v): CR-110 says "Providencia" for 1845 (A1.1) and keeps "Cahuenga" for 13 January 1847 everywhere (F5, A2.1, A2.4, A3.1.2). Correct.
- **M21.** Checks that passed (your questions vi, vii): Carson, Taos and the Colonel agree with `CR-066` (`EB-11`, `EB-14`, `EB-19`–`EB-26`), `L243`, `L537`, `L545`, `L681` and with `CR-108` §A0.6, §A1.1 (the trough), §A1.2 and `D-29` (the Plutarch). Sutter in 1844–45 agrees with `CR-108` §A2.1–§A2.3 and `CR-112` §A3–§A4: the fort in mid-September 1844, the books and the wine, the Sobrante of February 1845 left unconfirmed, capture at Providencia, release on Elias's arithmetic.

## 5. Historical spot-checks

| # | Claim (*Hist.* in the draft) | Result |
|---|---|---|
| 1 | Micheltorena grants Las Mariposas to Alvarado, February 1844 | Confirmed (Miller: "in February the governor granted Don Juan the large tract of Las Mariposas"; the 29th is the Supreme Court's date) |
| 2 | Alvarado's deed of February 1847 to Frémont through Larkin for $3,000 | Confirmed (Miller; Bancroft as cited by Miller). Day disputed: the 10th in the case, the 14th in Miller |
| 3 | The grantee's undertaking not to sell, alienate or mortgage | Confirmed (*Frémont v. United States*, 58 U.S. 542) |
| 4 | Frémont left $3,000 with Larkin for land near San José | Confirmed in substance (Mission San José in most accounts) |
| 5 | The Supreme Court confirmed the grant in 1855 | Confirmed |
| 6 | Alvarado never saw or improved the land | Confirmed (Miller) |
| 7 | Soscol: sold by Micheltorena for $5,000 and supplies; voided 1862 because a governor could give and not sell | Confirmed (Rosenus; `CR-112`'s claim, on which S1 rests) |
| 8 | Frémont arrested at Fort Leavenworth, August 1847 | Confirmed (22 August) |
| 9 | Court-martial verdict, 31 January 1848 | Confirmed (also `L240`) |
| 10 | Carson and Godey, the Fuentes raid, April 1844, two scalps, Frémont's praise | Confirmed. Page numbers not checked |
| 11 | The *Report* printed in 1845 | Confirmed |
| 12 | Carson's ride of 1847 with Beale by the Gila; Beale lifted on and off his horse | Confirmed |
| 13 | Carson in Benton's house; Jessie reads him *Mazeppa* | Confirmed (HistoryNet; he stayed at the house on C Street and she read him "Mazeppa's Ride") |
| 14 | Frémont not in Washington in June 1847 | Confirmed |
| 15 | Narciso Beaubien and Pablo Jaramillo hidden under a trough and killed | Confirmed, but not "in the Bent house" (M6) |
| 16 | Trials under Beaubien; Maxwell a juror; Salazar hanged for treason, 9 April 1847 | Confirmed (five for murder, one for treason, in Garrard) |
| 17 | The Western Department of July 1861 reached New Mexico | **Confirmed.** Created 3 July 1861; New Mexico Territory included; Frémont arrived 25 July. The "to verify" can go |
| 18 | Proclamation of 30 August 1861; removal in November | Confirmed |
| 19 | "Now, at once"; "quite a female politician"; Hay's diary of December 1863 | Confirmed as commonly quoted; exact wording still to check, as the draft says |
| 20 | 1856: Frémont and Dayton; Lincoln's 110 votes; Kalamazoo in August; Benton for Buchanan | Confirmed, all four |
| 21 | Frémont at Carson's house in Taos, winter 1849 | Confirmed (late January to mid-February) |
| 22 | The Sonorans on the Gila road; the keys to the trunks | Confirmed in substance |
| 23 | The Paris sentence of 1873: five years and 3,000 francs | Not confirmed by me. The Gazette is cited; a second source gives one year (M12) |
| 24 | The agents and bankers kept forty per cent | Confirmed (Chamberlain) |
| 25 | Estate lost by 1863; Arizona 1878–81; *Memoirs* 1887; rank restored 1890; died New York, 13 July 1890 | Confirmed |
| 26 | Jessie: house from the women of Los Angeles, 1891; died 27 December 1902 | Confirmed (but see M13) |
| 27 | Sutter died in Washington, June 1880, still petitioning | Confirmed (18 June) |
| 28 | Carson died May 1868 at Fort Lyon, a month after Josefa | Confirmed |
| 29 | Lincoln voted against paying Frémont's California expenses, 1848 | Not found by me. Rests on `CR-068 M4` (Beveridge, House Journal) |
| 30 | Plutarch: *Solon* 14, 25, 29–31; *Poplicola* 10–11; no Comparison for Pyrrhos and Marius | Confirmed |
| 31 | *Mazeppa* (1819), the ride, "For time at last sets all things even"; Ivan Skoropadsky made hetman in 1708 | Confirmed. Pavlo's descent is from the same family, collaterally |
| 32 | Frémont's father a French émigré of the Revolution | Doubtful (M16) |
| 33 | Dacier's tome I (1721) | Not found; the draft says so |
| 34 | Hurtado on March 1844: drafts at a fifth off, Téllez, the sugar trial | Not checked (no copy). Dates of Frémont's stay are right |

Thirty-four checked: twenty-seven confirmed, one confirmed with a correction, one doubtful, five not found or not checked.

## 6. Integration readiness

### Literary judgement, briefly

- **Agency.** Elias learns, hears and reads in this strand. He acts three times: the advice at Gavilan (`CR-112`'s scene), the reading of the scalps, and the answer of 1848, which is blank (S11).
- **One device, many times.** Almost every beat ends on "the Chronicler does not say; the reader sees". It is the right effect at Carson's absence from the last Comparison. Used at the trough, *Mazeppa*, Pisistratus, the misfit codas and Jessie's motive as well, it will thin. *Mazeppa* carries four meanings (`D-21`); two would land.
- **Jessie's interchapter** is a room in which a poem is read, a letter dictated and a copy made, by a woman whose motive is withheld and who "uses nothing". Its conflict should be Carson's: what he will and will not say about a court his friends sat on.
- **The tail.** After 1861 the double is offstage for twenty-nine years and three bridges. "The founder's ledger ends the hero a second time" claims more than a register's letter to a Paris lawyer delivers. One bridge at 1890 could carry 1873.
- **The Frémont Comparison ends on Carson**, "never a subject". It is a good image. It also spends, eleven years early, the absence that A4 saves for 1872.
- **What `D-23` costs.** The interchapter given up is the only one in Book I that stands on the Texas line and watches the travel-paper controls (`L763`: "its border assists a slaveholding partner"). The roster loses its one view of the founder's Republic from below in those years, and gains a second view from a Washington parlour. The author approved the swap; he should know which thread it drops.

### (a) Storyline passages to rewrite or extend

| Line | What CR-110 adds | In `## B`? |
|---|---|---|
| `L176` / `L191` | Carson asks for Theseus (K2). `L191` is the better place | `L176` only |
| `L193` | The volume's later fate (pointer to 1887) | No |
| `L216` | Sutter's story of March 1844 and the last draft (F1) | Yes |
| `L222` | Optional: Elias already knows the legend when the expedition is reported | No |
| `L228` | What is said on the road (F2); the hour (S5) | Yes |
| `L238` | Frémont's road out; Carson and Beale; the money left with Larkin | "none" — too little |
| `L240` | Fort Leavenworth, August 1847; the sale of 10 February 1847 here or at `L247` | Arrest yes; sale no |
| `L243` | Carson's letter and Elias's answer | Yes |
| `L247` | Jessie gives Vallejo the letter | Yes, conditional |
| `L249` | The *Globe* and the letter in one baggage; reword "travels ... with the convention" | Yes; rewording no |
| §5, after `L262` | Taos, January 1849; Frémont enters by the Gila (with `CR-109` §A5) | No |
| `L285` and its neighbours | The register confirms Las Mariposas in 1852; the rulings | "need a home" only |
| §8, `L394`–`L422` | 1856: the convention, "Thorne's tenant", Benton, Buchanan | "need a home" only |
| §9, `L466`–`L479` | The Western Department, the proclamation, the removal; the escrow | Department yes; escrow no |
| `L545` | Carson cannot read the convention he carries | No |
| §12, near `L699` | Carson's death, May 1868 | No |
| §13, `L742`–`L763` | The railroad application and the register's line; Paris, 1873 | No |
| §19 | Sutter's death at Hock Farm, June 1880 | No |
| `L997` | The *Memoirs* in 1887; the letter and the Plutarch buried with him | No |
| §25 | 1890 and 1902 | Yes |

### (b) Lines two drafts would both rewrite, and who goes first

| Line | Drafts | Order |
|---|---|---|
| `L216` | `CR-108` (the fort on credit), CR-110 (F1) | `CR-108`, then CR-110 adds one clause |
| `L228` | CR-110 (the road), `CR-112` (Castro below; the day not named) | Write once, together; the two halves are one scene (S5) |
| `L240` / `L247` | `CR-108` (the gold, the seven), CR-110 (arrest, letter), `CR-112` (the Mariposa clause) | `CR-108`, CR-110, then `CR-112` checks that the sale is there (S6) |
| `L249` | CR-110 (two papers), `CR-109` (the pardon the same day, at `L280`) | CR-110 first |
| `L280`–`L292` | `CR-108` (Sobrante, treaties), CR-110 (Las Mariposas), `CR-109` (five notes), `CR-112` (Soscol, Alvarado's seat, the register's rule) | The heaviest collision. `CR-108` writes Sutter; CR-110 adds the confirmation; `CR-112` adds Soscol and must then correct "two rulings" (S1) |
| `L390`–`L394` | `CR-111` (the warning, the toast, its essay), CR-110 (essay placement only) | No text collision; a placement decision (S3) |
| §9, `L479` | `CR-112` (Alvarado's speech), CR-110 (Frémont's department nearby) | Independent |
| `L997` | CR-110 (burial), `CR-108` `D-29` (states it, lists no line), `CR-112` (§21, `L993`–`L997`) | CR-110 writes it; `CR-112` builds round it |
| Character docs | `CT-ALVARADO`, `CT-VALLEJO`, `CT-SUTTER`, `CT-FREMONT`, `CT-THOMAS-LARKIN` are each touched by three or four drafts | One pass per person after all five, not five passes |

### (c) Is second place right?

Yes. CR-110 needs only `CR-108` (Sutter's scenes, Olompali, the exchange, the Plutarch). `CR-109` cites CR-110 (§A1.7, §A1.10, §A5), `CR-111` cites it (R6, R7), `CR-112` builds on F2, F7 and `D-17`. Nothing in CR-110 needs `CR-109`, once B3 is fixed and it stops waiting for it.

One condition. A0.4, A1.3 and `D-24` should be brought into line with `CR-112` **before** CR-110 goes in, as a revision 8 of the text. Otherwise `CT-ALVARADO` and `CT-VALLEJO` are written once in CR-110's words and rewritten three CRs later.

In practice the five should be integrated in one pass on one branch, in the stated order, with the storyline lines of (b) written once each. Anchors must be re-derived after `CR-108`: every line number in CR-110 will move.

### (d) What still needs the author

1. The railroad's company, route and end (B1).
2. What Las Mariposas pays Frémont (B2).
3. Where the Solon–Poplicola essay goes (S3).
4. The wording of the rulings of 1852 across `CR-108`, CR-110 and `CR-112` (S1).
5. Jessie's house (S7).
6. What Elias's answer says, who carries it, whether it survives (S11; OPEN in the draft).
7. Who buys Las Mariposas at auction (OPEN in the draft).
8. How Peirce's interchapter of 1856 earns its place (OPEN in the draft), now in a crowded year (S3).
9. Whether Maxwell is registered (S9).
10. The four unverified items the draft lists: tome I of the French Dacier, Frémont's father, Lincoln's note and Hay's entry, Maxwell's literacy. Skoropadskyi's descent and the department's extent can be closed.

### (e) Entries integration needs that the draft does not list

- **`canon_facts.toml` (through `## Fact changes`):** `died` 1902, December, on `CT-JESSIE-FREMONT`; `add_person` or death facts for `CT-SUTTER` (1880, June), `CT-FREMONT` (1890, July) and `CT-KIT-CARSON` (1868, May). Consider events for the deed of 10 February 1847 and the Paris sentence of 1873, with general year groups as the template requires.
- **Registry:** `CT-JESSIE-FREMONT` (new; the count goes from 485 to 486 only if CR-110 lands alone; none of the four siblings adds a person, so 486 holds for the set). A decision on Lucien Maxwell. The list of unregistered historical figures (S9). `CT-ELIAS` gains a note too (the answer; the burial) and is missing from the list.
- **Ledger:** none required. A one-line statement that the escrow and the unaccepted offer of running rights are not instruments.
- **`change_requests.json`:** the CR-110 entry with its forty-two decisions and facts.
- **Coverage comments** in the storyline at each passage of (a).
- **`CR-107`:** the roster amendment, recorded as a tension (S10).
- **`AGENTS.md`:** a CR-110 paragraph and the registry count.
- **`historical_background.md`:** as `## B` says, plus the Soscol principle if S1 is taken, and the divergences of place (Sutter at Hock Farm, Carson at Taos, Jessie's papers).

### (f) Size

Medium, and smaller in the storyline than its siblings. About fifteen to twenty sentences across some eighteen lines, none of them a rewrite of a paragraph. No workbook, no ledger entry, one new person.

The weight is elsewhere: twelve character entries and one new one in both the bible and the registry; a long `historical_background.md` section with its sources; the `CR-107` roster; `CR-068-lincoln-career.md` K8 and `CR-066 EB-14`.

Before that, a revision 8: B1 and B2 are a paragraph each, B3 is the status block and three Impact notes, S1 to S6 are a sentence or a table row each. I would put revision 8 at an hour or two of drafting plus two author decisions (B1, S3), and the integration itself at half a day if done alone, less if done in one pass with the other four.

## 7. What works

- **The premise.** The reader knows three endings the Chronicler cannot. That gap is real, cheap and renewable, and the draft never explains it on the page.
- **Carson as witness.** A man who carries papers he cannot read, from the *Report* at Gavilan to the convention at Fort Garland to the letter he dictates. `L545`'s convention gains its meaning for free.
- **The provenance of the childhood.** The founder's boyhood survives only in the fair copy made by the legend's author, and the original goes into the ground inside the unreturned book. It closes `CR-066`'s Plutarch and `CR-108` `D-29` in one stroke.
- **One envoy, two papers.** Lincoln's speech and Carson's grief reach Elias in the same baggage in the year of the gold. It uses `L249` exactly as canon has it.
- **Restraint about the Colonel.** The letter takes no side, Josefa is kept out of the court she did not attend, and `L243`'s "never established" is protected in three separate places.
- **The turning point of the Frémont Comparison.** Acting on one's own authority, asked of both men and left there, with Olompali's single flash to supply the rest. It honours `CR-108` `D-25` without repeating it.
- **Honest labels.** The draft says which canon it rests on is still PROPOSED, and marks what it has not verified. Most of what this review found, it had half-found itself and filed under OPEN.
- **Mechanics.** Every anchor holds. Preflight passes. The 1845 action is called Providencia throughout.
