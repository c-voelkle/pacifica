# CR-112, revision 3 — second fresh-context review

**What I had.** `book-agent/revision/CR-112.md` (revision 3, all 689 lines), `AGENTS.md`, `CR-TEMPLATE.md`, `master_storyline.md` (every cited line opened, plus §9–§10, §17, §20–§22 and every line naming one of the four men), `canon_facts.toml`, `character_registry.json`, `commitments/data/ledger.toml`, the sibling drafts `CR-108.md` (rev. 16), `CR-109.md` (rev. 7), `CR-111.md` (rev. 5) and `/home/claude/review-inputs/CR-110.md` (rev. 7), and the cited `CR-068`, `CR-071`, `CR-038` files. For history I grepped the author's scans of Miller, Rosenus, Salomon and Bancroft II and IV, and fetched one web page. I read no `-review` or `-outline` file and nothing under `outputs/sessions/`. I ran `preflight.py --draft` on the candidate (0 errors, 1 expected warning for `CR-110`). I changed, moved and deleted nothing; this file is my only output.

## 1. Summary

**Verdict: the design is sound and approvable; the document is not yet safe to integrate from.** No protected intent is touched. No invented named character is added. I found no hard contradiction with approved canon in the body text. Dates, ages and who-is-alive are right throughout (I recomputed every one). The history is careful: 24 of 27 spot-checks confirm.

The problems are of three kinds.

1. **Stale instructions.** The body was revised (`D-33`–`D-43`) but the Impact notes, the Decisions table, the Registry list and two summary sentences were not. An integrator who follows `## B` literally writes a scene the draft itself forbids (B1).
2. **Soscol.** `D-34` reverses `D-7`, but nothing downstream follows: no Impact line, no ledger entry, and the claim "`CR-110` is unchanged" is not true of what a reader of `CR-110` and `L358` will see (B2).
3. **The five drafts are circular.** `CR-108` rev. 16 and `CR-111` rev. 5 already narrate `CR-112`'s decisions and cite it, while the merge order puts them before it (B3).

On the literary question: Alvarado's arc holds as a chain about *asking* (he never asks; Elias never warns; the letter says go and ask; the dying man forbids asking). It is over-determined at two points, the cause of death and the reason Elias is absent, and one layer should go at each (S1). The Sonoma library is clear on Vallejo's side and muddled on Elias's (S2).

## 2. Blockers

These block integration, not the author's approval of the design.

### B1. Impact notes, Decisions and Registry still carry the version the text replaced

**Problem.** Six places.

- *Pico's last meeting.* Text, §A7.4: "Santa Barbara, 1 June 1886 … An earlier version had Los Angeles in the winter of 1886–87; canon keeps Elias on Oʻahu that winter". `D-33`: "Replaces Pico's last meeting at Los Angeles in the winter of 1886–87". But `## B`: "**§21, `L993`–`L997`.** The fortieth anniversary on 31 May 1886 and Sonoma in June; **Pico in the winter of 1886–87**; the requiem at San Carlos".
- *The letter of 1861.* Text, §A7.2.4: "this draft claims no act of his for the letter". But `## B`: "**§9–§12, `L622`, `L650`.** One clause at the first renewal: **the Protector asks**." And `D-27` still reads "he writes Elias one letter **on asking each spring**", where `D-36` and the text have "go and ask in person".
- *Soscol.* `D-7`: "**Vallejo keeps Soscol under the register of 1852**". `D-34`: "the register voids it as a grant". `D-7` is not marked amended. Registry note: "`CT-VALLEJO` (… **Soscol kept** …)".
- *The list of 1855.* `D-35` and §A7.2.3: "So the list is not where the choice lay." But `D-26`: "Elias does not take his name off the list"; set piece 6: "he does not take one off"; `## B` §7: "Elias does not except him"; and the closing judgement in §A7.2: "Elias's **one act** in it is declining to make an exception."
- *The cut sentence at Sonoma.* `D-40`: "His sentence to Castro the night before is cut." But §A5, "What is history and what is not": "Elias in the escort, **his sentence to Castro**, the library conversation and the guide are invented."
- *Cahuenga for 1845.* §A4: "Canon … keeps 'Cahuenga' for the capitulation of January 1847". But Registry: "`CT-PIO-PICO` (the hill at **Cahuenga** …)", "`CT-CALEB` (gets the answer on the eve of **Cahuenga**)".

**Proposed fix.** Rewrite the `§21` and `L622` Impact lines; mark `D-7` "amended by `D-34`", `D-26` "amended by `D-35`", `D-27` "amended by `D-36`" and correct their wording, since this table is what goes into `change_requests.json`; fix set piece 6, the judgement sentence, the §A5 note and the two Registry notes. Decide the `L622` clause one way: either drop it, or point at what approved `CR-068` already has (S5).

### B2. Soscol is decided but not carried, and "CR-110 is unchanged" does not hold

**Problem.**

- `CR-112` §A7.3: "the register holds Soscol void as a grant, in the same term as the Sobrante. The Assembly then settles it by act … Sutter gets no such act." `T-5`: "`CR-110` stands." `## B`: "`CR-110` is unchanged."
- `CR-110` A1.3 is headed "**The two rulings of 1852**" and says: "the same register confirms the one grant … and voids the other. Both rulings turn on the grantor's power, not on the grantee". With Soscol there are three rulings and one special act for the sitting President. `CR-110` A1.5 has Sutter "still petitioning **the chambers** every session for the Sobrante; the register never moves": after `D-34` the chambers have moved once, for Vallejo, and Sutter's petition has a precedent that `CR-110` never mentions. `CR-108` §A7.3 has the same two-ruling account.
- Canon `L358` (APPROVED, `CR-033`): "Holders of the old grants who come forward get a surveyed patent within months and pay its cost in land". Soscol is now a grant that gets no patent and an act instead.
- `## B` has no line for any of it. `L353` ("develops its Benicia arsenal") and `L358` are not listed; Benicia's conveyance to the Republic appears nowhere in the Impact notes.
- `## E` says "none" under New commitments. The act conveys a townsite and arsenal ground to the Republic for a title: the ledger has 35 entries of kind `settlement` and 33 of kind `law`.

**Proposed fix.** Add Impact lines for `L353`, `L358` and the Sutter passage `CR-108` adds in §5–§6. State under "Other drafts" that `CR-110` A1.3 and A1.5 and `CR-108` §A7.3 each gain one clause (three rulings; the act Sutter is refused). Decide whether the Soscol act is a ledger commitment (I think yes: `C-1852-SOSCOL`, kind `settlement`). Say who owns the town in between: in history Vallejo deeded Benicia to Semple and Larkin in 1846–47, and Semple is one of his Bear Flag captors.

### B3. The merge order cannot be followed as written

**Problem.** Status: "Merge order: `CR-108` → `CR-110` → `CR-109` → `CR-111` → `CR-112`." But:

- `CR-108` rev. 16 already contains `CR-112`'s decisions and cites it: §A2.1 "(`D-45`; `CR-112` outline §C3)", §A2.5 "**The date in 1845 (`CR-112` §A5)**", §A5.6 "**1855 does not change this (`CR-112` §A7.2).** In the panic of February 1855 Alvarado's paper is protested".
- `CR-111` rev. 5 does the same: §A3.1 "**What it costs (`CR-112` §A7.2).** … The notes are protested, the Monterey house is sold, and Alvarado resigns his seat"; §A4 "dead in January 1862".
- So integrating `CR-108` or `CR-111` first writes `CR-112`'s facts into canon before `CR-112` is integrated, and their register entries cite a CR with no entry.
- `CR-108`'s own Impact note is stale against its text: "`L216` and §3 … the riflemen's camp at Providencia with Caleb (**Elias's solo land-title turn**)". Its `D-43` says "Elias does not turn the riflemen alone." `CR-112` `## B` says of `L218`–`L224`: "Carried by `CR-108`: La Brea and the ford; Elias beside McKinley and Wilson; Pico on the hill". `CR-108`'s Impact notes list none of these three.

**Proposed fix.** Integrate the five in one pass on one branch, with one coverage plan per canon line (§6b below), and say so in the Status of all five. Correct `CR-108`'s `L216` Impact line before that pass, or move the 1844–45 Impact lines here and have `CR-108` point to them.

## 3. Substantive

### S1. Alvarado's end: the chain works, two links are doubled

The three parts do work together, as one figure about asking. 1848–55: "He never asks Elias for anything". 1852–55: Elias "never warned him. He told himself a godson does not audit his godfather." 1861: "Go and ask them yourself". 1862: "Alvarado forbids anyone to send for him: the Godfather has never asked his godson for anything". That is a clean line and it is the best thing in the draft. Two places are over-built.

- **The death has four causes and the thesis names a fifth.** §A7.2 opens: the Republic gives him "importance without work, and he lasts twenty years less"; it closes: "He is the only one of the four the Republic kills. It does it with a favour". But `D-37` says: "Seven years of San Pablo have not done it", and what does it is Valentin's death (history's, which the historical man survived by twenty-one years), then drink, then the chest, then the rains. The reader is told the Republic killed him and shown a child's death the Republic had no part in. *Fix:* keep Valentin (it is true, and the date is uncanny: Miller has him buried on 7 June 1861) but drop "the only one the Republic kills. It does it with a favour". Let the trade stand as stated: "his pupil, his credit and twenty years".
- **Elias's absence has three devices.** The forbidden message; the flood that holds Martina's letter four days; arrival "a day late"; and then a fourth, Martina's lifelong silence. The first alone carries the meaning: he is not there because he was not asked, as Alvarado was not warned because he did not ask. The flood turns a choice into an accident. *Fix:* cut the four days and the day late. Elias learns of the death with the country and comes for the funeral. Keep Martina's silence; it pays off in May 1875.
- **1855 is explained four times.** No exception is possible; he cannot buy the notes; Alvarado would send money back; money goes through Vallejo "and Alvarado knows whose it is". The last two contradict each other. Keep the silence and the uncle's loan; cut "Alvarado would send the money back".
- **How Elias saw the paper is not established.** §A7.2.3: "the register and the gazette he built showed him, **month by month**, that name on more and more notes." `CR-109` A1.9: "a **quarterly** gazette … It carries each county's receipts and spending and it carries names: claims entered, men who have filed, the dead of a caved bank". Canon `L285`: the register is of land ("Each sale is entered in a public register … and the entry is the title"). Neither records endorsements on commercial paper. `CR-111` §A3.1 repeats the claim ("his own register showed him the paper piling up"). *Fix:* name the real channel: the Superintendency's discount desk or the mint's bullion advances see the houses' paper; or notes secured on land are recorded as mortgages. One clause, in both drafts.
- **They sat on the same Council.** Canon `L282`: Elias "receives the superintendency, a seat on the council". Alvarado sits there from 1852. The three years of silence were kept across one table. The draft does not use this; it should, in a clause.

### S2. The Sonoma library: clear for Vallejo, four different statements for Elias

- `D-41`: "Vallejo … thinks he has won; Elias is not convinced and does not say so."
- §A5.4 heading: "Nobody wins it, and **each thinks otherwise**." Set piece 4: "the argument **each thinks he had the better of**."
- §A5.4 body: Elias "has stopped because he has learned what he came to learn … that this man will need to be shown and cannot be told." That is a man who knows he did not win.
- §A5.6: "**One of them is wrong** about the evening". "What the scene is for": "**each leaves thinking the other came some way toward him**."

Only Vallejo misreads. Elias reads correctly. Say that, and drop "each". As written it is not an argument each thinks he had the better of.

Two further points.

- **Vallejo's best historical argument is missing, and it answers Elias's best line.** Elias: "They would send you a governor, Don Guadalupe. From Tennessee." The speech Rosenus prints has Vallejo meet exactly this: "we shall not become subjects, but fellow-citizens … choosing our own federal and local rulers", and against Europe: "We are republicans". Give Vallejo "a State, not a territory; we would elect him". Then Elias truly has no answer but an opinion, which is what `D-41` wants.
- **The payoff does not arrive.** §A5: "at Sonoma in June 1886 (§A7.3), the old man can say that he was never persuaded, only outvoted, and Elias can say the same." §A7.3's exchange is about 1855 ("I told you in 'fifty-five"), not 1845, and "Elias can say the same" has no sense: Elias was not outvoted. Either write the 1886 line to answer the library, or cut the promise.

### S3. Vallejo's speech is put at the wrong meeting (*Hist.*)

§A1: "Castro's military junta at Monterey (2 and 11 April) … Vallejo argues **there** for joining the United States (Miller; Rosenus)". §A5: "he argued for joining the United States at the Monterey junta of April 1846".

- Miller puts it at "a junta mixta (meaning that it included civilian residents) … on **March 27** at the home of Thomas Larkin", before the military junta of 2 and 11 April, which he treats separately.
- Rosenus: "Bancroft had doubts about the text and the specific place where the speech was given … Vallejo gave the speech at one or more informal gatherings during the period of the military consejo. … The text may have been doctored".
- At the same gathering, by both books, Castro spoke for a French protectorate, Hartnell and Spence for England, and Rafael González and Pablo de la Guerra for "California libre, soberana, y independiente".

*Fix:* "at an informal mixed gathering at Monterey in late March or early April 1846 (Miller; Rosenus; Bancroft doubts text and place)". And consider the rest: it is material for §A1's hinge. Castro wanting France, and de la Guerra and González crying independence ten weeks before Santa Barbara, are history's own evidence that each of the four came for his own reason.

### S4. The crossing of May–June 1886 stands on nothing in canon and is not recorded as a fact

`D-33` is a good repair. But:

- Canon §20: Noe "becomes physician to the failing founder in 1885", and "Julian is born in 1886". The draft's "against his physician's advice" is Noe's advice, in the year she bears his son. The month of the birth is open in canon. The author should place the crossing against it and say who travels.
- §A7.3: the Constitution "is fourteen months off and **both men know it is coming** (`CR-071`: the triggers of 1885–86)". Of canon's triggers (`L976`) only the Port Hamilton resolution of 1885 is past in June 1886. The water decision is "October 1886", the Party takes California's legislature "in November", and Elias's draft is "December 1886". In June 1886 the Committee party holds the legislature. "Both know what he intends" is safe; "fourteen months off" is hindsight.
- Who presides on the platform on 31 May 1886? The President of California for that year is OPEN (`D-8`), and he is the host. Set piece 11 cannot be written without him.
- `## B` anchors the crossing at "`L993`–`L997`", which are 1 August 1887 and the deathbed. It belongs between `L970` and `L976`.
- The crossing is a dated fact about Elias's whereabouts that later CRs could contradict. It is not in `## Fact changes`.

### S5. The letter of 1861 has a payoff in approved canon that the draft does not see

The letter: "do not send for it. Go and ask them yourself, in their own house, and let them see your face while they decide."

`CR-068` (approved), G4/B9: in May 1863 Hawaii's legislature puts the renewal over, and Elias "sails for Honolulu, leaving his capital in the last weeks of his term for the chamber that can end it … It passes on a man who crossed an ocean to be questioned by the body that could dismiss him."

Against it, canon `L650`: "Monterey expects the mid-May steamer to carry Elias's request to Honolulu's legislature". So the ordinary practice is to send, and once he goes. That is the letter, obeyed once, two years late, with nobody saying so. The draft's Impact clause ("at the first renewal: the Protector asks") points at 1862, where canon `L568` has Vallejo, not Elias, before the assembly. Point it at 1863 instead and claim nothing: the reader makes the link.

Smaller: the draft calls the counsel "the lesson of 1845 a last time, that a thing asked for in person is a thing the giver still owns." `CR-108` §A2 gives two lessons of 1845 ("let Castro believe the mercy was his"; "Here the man is heard before the figure"). Neither is this one.

### S6. The funeral in the flood

§A7.2.5: the floods "have closed the Sacramento valley and the bay roads" and hold one letter four days. §A8: at the funeral are "Vallejo, Pico, Elias", "a great many godchildren", "Half the Republic's godchildren … in the churchyard". Pico lives at Los Angeles, which the same storms cut off for weeks. Either the flood stops travel or it does not. If S1's cut is taken this resolves itself; if not, hold the burial (the vault at St Mary's) or put Pico in the north on other business.

A related point: the Republic of 1862 has "telegraph lines toward Carson" (`L454`) and a staff that plans "by rail, river and telegraph" (`L385`). A letter is the wrong instrument between San Pablo and the confederal seat unless the wires are down. Say they are; in history they were.

### S7. Vallejo "signs last" is a new fact with no decision and no Impact line

§A5.4: "at Santa Barbara, where Vallejo signs last (this draft's; `L232` has him only reluctant)". No `D-` number, no Impact note for `L232`, nothing in `CR-108` §A3. Decide it or cut it.

### S8. The trades: three distinct, one blurred

Asked whether the four trades are distinct. Stated in one sentence each, from §A7:

- Castro keeps country, rank and command; gives up being anyone's patron. Clear.
- Alvarado keeps his name as lawgiver; loses pupil, credit and twenty years. Clear.
- Pico keeps country and fortune; gives up Mexico and the south's independence of the northern treasury. Clear, and now his alone (`D-38`).
- Vallejo "keeps his land, his standing and a public life twenty years longer … He gives up being right in public." This is the one that fails the premise. §A0.2: "What he loses, he loses to Elias." Vallejo loses his argument to the convention of 1846, before Elias matters, and §A7.3 later says "Here he has lost nothing". What he loses *to Elias* is in `CR-109` and `CR-111`, not here: the secret of the gold, the first offer of the presidency ("He knows he was asked second"), and the crowd of 1851. Name that as the trade: he keeps everything history took and is never once the first man in his own Republic.

Also §A7.3 "He keeps his land" needs "less Benicia" after `D-34`.

### S9. Length and repetition

689 lines decide forty-three things whose canon footprint is about forty sentences. About 200 lines can go without loss.

- **Move to `historical_background.md` now** (AGENTS: "Keep historical research … in `historical_background.md`"): "What history gives" in §A3, §A4, §A5, §A6; "What the place gives"; the *Hist.* biographies heading §A7.1, §A7.3, §A7.4. About 60 lines.
- **Said twice, verbatim or nearly.** "It is the kind of army he was marched by from Santa Fe to Mexico: unpaid men under officers who are owed pay" (§A3 "Why he cares" 2 and "The scene" 1). "The scene" item 1 as a whole restates "Before the scene". Castro "never tests another" (§A2, §A3.6, and `CR-108`). The arrests of 1840 (four times in §A3, twice in §A7.1). Bancroft's verdict on Castro (§A7.1 twice, §A3 once). "The Americans of 1849 arrive having read that he is a braggart and a coward" (§A3 and §A7.1). The Carquinez grant as a debt (§A2 and §A4). "The conclusion first … named here and not again" (§A3.4), after §A2 has already named it.
- **Edit-memo residue.** "An earlier version had …" four times (§A7.1, §A7.3, §A7.4, `T-4`); "The check … (made 9 December 2026; passes)" twice; "Done in `CR-108` revisions 11–13"; §A8 "Three candidates. They are not exclusive." beside "All three stay". These belong in the status block or nowhere.
- **Whose question is whose** still does not agree. §A2: "Castro had asked where his Spanish was from; Alvarado is the first to ask where his mind is from." §A5.4: "Castro asked what the governor would do, Alvarado who taught him, and Pico … what he wanted that day."
- **Over-explained.** Most "What the scene is for" and "What … sets going" blocks tell the author what he has just read. Keep the ones that bind another CR (Santa Barbara, the three histories).

### S10. The Solon essay now sits in the chapter of the ruin

`CR-110` `D-24`: "The Solon–Poplicola essay sits in the chapter of 1855–56". A0.4: Alvarado "lives to see his godson govern through the constitution he made." After `CR-112` that chapter opens with the godson's staff bankrupting Solon, and Solon dies at fifty-two, not "in old age". The essay is not contradicted, and the Solon act of 1861 is true to Plutarch (*Solon* 29–31). But "Nothing in it changes" should become "its essay must be written knowing February 1855", and `CR-110`'s Impact notes should say so.

## 4. Minor

- **M1.** Castro's birth: `## Fact changes` has 1808 (approximate); §A3 makes him "thirty-six" in November 1844; §A7.1 prints Bancroft's "Born about 1810". Keep 1808 and say once that Bancroft differs.
- **M2.** Why is Alvarado "without office" in February 1847 in the Republic? The *Hist.* reason (a paroled prisoner) is gone, and §A1 says of 1847–48 "All four are in office or in honour". One clause: he holds no paid post until the mission to Querétaro.
- **M3.** "In 1852 the register … voids the undertaking (`CR-110` A1.3)". `CR-110` says the register confirms the grant; it does not say it voids the clause.
- **M4.** `D-10`: "in the grantor's own language, Spanish or English". The Republic has German, Chinese, Hawaiian and Native grantors. "In a language the grantor reads, or with a sworn reading before the recorder."
- **M5.** §A6.1: "He has ridden in the general's escort before; he has not been sent for." Canon `L220` has him "Castro's surveyor and adviser on coastal defense" for a year by then. "Not sent for *in a crisis*."
- **M6.** §A6.3 "Leave the road east … with nobody on it"; §A6.7 "Elias is on the east road on the 10th". Say he waits off it.
- **M7.** Rosenus has Mare Island "on the Soscol", and the deed's bounds name it. Canon `L353` builds "Mare Island naval facilities". The settlement should say whether Mare Island is in or out.
- **M8.** *Leonor*: by Miller, Vallejo bought the books; Castro and Alvarado read them. "Had got forbidden books off the ship" for all three is loose.
- **M9.** §A7.2.2: the open table is at Monterey, the Council at Sacramento (`L351`), the family at San Pablo. Workable, but Monterey after 1849 is no longer where "every room" is.
- **M10.** May 1875: no cable to Oʻahu before 1879 (`L880`), and canon has Elias choose Kāneʻohe Bay "In 1875". For the burial he must already be in California that May. Say so.
- **M11.** The unregistered-names list omits people the text names: Joaquín de la Torre (who speaks to Elias at La Brea and commands at Olompali in `CR-108`), Isaac Graham, Charles Weber, Rafael González, Botello, Valentin Alvarado, Platon Vallejo, Captain Blake, Father Durán, Manuel Castro, Mellus and Howard. Martina Castro de Alvarado acts in two CRs (the baile; the message she sends and the silence she keeps) and should probably be registered; that is the author's call.
- **M12.** Canon `L493` (APPROVED): in July 1861 Andrés Pico "answers for them at all hazards and offers lancers, his brother Pío says the same". It supports §A7.4 and is not cited.
- **M13.** §A7.2.3 "the year before the second Committee calls the Republic one man's household (`L392`)". `L392` says "a combined personal dictatorship". Keep the citation, lose the pseudo-quotation.
- **M14.** "Canon this CR stands on" lists `L390`, `L394`, `L622`, `L650` but not `L285`, `L351`, `L358`, `L477`, `L493`, `L568`, `L976`, `L1074`, all of which the draft leans on or must touch.
- **M15.** Rules: no breach of protected intent. Prose beyond synopsis appears only in the five-paragraph Monterey sample and in dialogue lines, all labelled. Citation form and template headings pass preflight. `## Canon tensions` is well formed; `T-5` is a tension with a draft, not with canon, and the real canon tension there (`L358`) is not stated.

## 5. Historical spot-checks

Source key: M = Miller, R = Rosenus, S = Salomon, B2/B4 = Bancroft II/IV (author's scans); W = Wikipedia, "José Castro" (stored copy).

| # | Claim in the draft | Result | Source |
|---|---|---|---|
| 1 | Valentin born 1854, sickly, died at seven; June 1861 | **Confirmed**; buried 7 June 1861, St Mary's, Oakland | M, text and appendix |
| 2 | Six living children in January 1862 | Confirmed by M's list (Delfina, Juan Cosme, Augustus, Celinda, Henry, Adelina) | M appendix |
| 3 | St Paul's, San Pablo, 1864, on land Alvarado gave | Confirmed: "almost four acres"; dedicated July 1864 | M |
| 4 | Martina died May 1875; funeral St Paul's, burial St Mary's | Confirmed; "five living children" then. Celinda had died 5 April 1875 | M |
| 5 | Monterey house mortgaged to McKinley Sept 1848, foreclosed 1855 | Confirmed ($3,500) | M |
| 6 | El Alisal borrowed on 1851, sheriff's sale 1852 | Confirmed | M |
| 7 | Mariposas sold through Larkin, $3,000; creditors Mellus and Howard | Confirmed; M dates it 14 Feb 1847, as the draft notes | M |
| 8 | Married by proxy 1839; Pico godfather 1838 while under arrest | Confirmed | M |
| 9 | Died of a bronchial illness | Confirmed: "after a bronchial illness of several months", 13 July 1882 | M |
| 10 | Vallejo argued for the United States "at the Monterey junta of April 1846" | **Wrong meeting.** M: junta mixta at Larkin's, 27 March. R: informal gatherings; Bancroft doubts text and place | M, R (S3) |
| 11 | Military junta of 2 and 11 April: Paredes recognised, Pico's confirmation disowned, Pico asked north | Confirmed | M |
| 12 | Soscol: $5,000 cash and about $11,000 in supplies for the battalion | Confirmed; granted 15 March 1843, deeded a year later, 80,000 acres | R |
| 13 | US Supreme Court voids Soscol 24 March 1862; could give, not sell | Confirmed. Two more grounds (over eleven leagues; not recorded) are omitted | R |
| 14 | Frisbie managed his money "for a tenth" | Confirmed ("approximately 10 percent") | R |
| 15 | Vallejo dismisses Sonoma garrison 28 Nov 1844 | Confirmed | R, B4 |
| 16 | Horticulture board; Arbor Day 1886; redwoods | Confirmed | R |
| 17 | Customs 1844: $75,625, of which $40,489 to the general; year before about $52,000 | Confirmed. The "civil list of about $100,000" is from a note on 1843 | B4 |
| 18 | 1845: one third to the governor, two thirds to the general, after debts | Confirmed | B4 |
| 19 | Proclamation of 18 Nov 1844: death without quarter for foreigners; march on the 22nd with about 150, "the necessity of eating" | Confirmed. The proclamation also offers pardon "within eight days" | B4 |
| 20 | Castro joins at La Brea near San Juan, with reluctance | Confirmed | B4 |
| 21 | *Savannah* officers, 13–14 Nov; the letter at 2 or 3 a.m.; the ox-cart | Confirmed (Wood) | B4 |
| 22 | Sonoma, 6 Nov 1845: Leese interprets; decree's terms; the fort on the 11th | Confirmed | B4 |
| 23 | Castro: sub-jefe político of the Baja frontier from about 1856; killed 1860 by Manuel Márquez; widow living 1877 | Confirmed. February and burial at Carmel are from W only | B2, W |
| 24 | Forster deed 1864, in English, all for half | Confirmed. S takes Pico's side; the jury of 1873 did not | S |
| 25 | Cohn 1883; known ten years; a sale, not a loan | Confirmed | S |
| 26 | Andrés owed about $60,000 by 1862; *Juno*, 2 July 1846, four hours; St Vincent's with a bishop; "animals on exhibit" | All confirmed | S |
| 27 | The great flood, December 1861–January 1862 | Not in the books. Consistent with canon `L517` ("the month of the flood") and `L568`. Roads and wires being cut is general knowledge, unchecked |  — |

Not checkable here: compadrazgo as "how the country made strangers into kin" (S uses *compadre* and *compadrazgo* throughout as the elite's bond; the general claim is safe); a legislature hearing a former governor (ordinary courtesy of the floor in American practice; no source read).

## 6. Integration readiness

### (a) Storyline passages to rewrite or extend, and whether `## B` covers them

| Line | What `CR-112` adds | In `## B`? |
|---|---|---|
| `L216` | The customs house; why he rides | Left to `CR-108`; `CR-108`'s own note does not list it |
| `L218` | La Brea, the ford, the miss about the eighth day; Pico on the hill | Yes, "carried by `CR-108`" (but see B3) |
| `L220`–`L224` | Sonoma, 6 Nov 1845; the library; the survey ride | Yes, one sentence |
| `L228` | The paraded force, the open road, the day not named | Yes |
| `L232` | "Vallejo signs last" | **No** (S7) |
| `L236` | The *Juno* on 2 July, "can stand before it" | **No**; optional |
| `L247`, `L257` | Alvarado sold the Mariposa that February | Yes |
| `L280` | Pico after 1850 | Yes |
| `L282`, `L351` | Alvarado's Council seat, 1852–55 | `L282` yes; **`L351` no** |
| `L285` | The conveyance rule at "the entry is the title" | Yes |
| `L353`, `L358` | Soscol void, the act, Benicia and the arsenal ground | **No** (B2) |
| `L361` | Alvarado's paper protested; the house sold | Yes; wording stale (B1) |
| `L385` or near | Castro's death, February 1860; the last exchange | Yes, as "§8" without a line |
| `L479` | The OPEN participants: the hearing at Sacramento, the letter | Yes |
| `L517` or near (§10) | Alvarado's death and funeral, January 1862 | Placed under "§9, `L479`"; **wrong section** |
| `L568` | Nothing needed | — |
| `L622`, `L650` | "The Protector asks" | Yes, but contradicts the text (B1, S5) |
| near `L662`–`L671` | Vallejo declines in 1867 | Yes, as "§13 and after", **no line** |
| §17, `L872`–`L880` | Martina's funeral, May 1875; the histories of 1875–77 | Yes, **no line** |
| `L884` | The gunboat named for the dead lawgiver | Yes |
| `L966`–`L976` | The crossing of May–June 1886 | **Anchored at the wrong lines**, with a stale clause (B1, S4) |
| `L997` | The requiem at San Carlos | Yes |
| `L1074` | Vallejo College named in his lifetime; he does not attend | **No** |
| §25 | Vallejo's death 1890, Pico's 1894 | Yes, **no line** |
| `L2161`–`L2164` | Unresolved items 4 and 7 narrowed | **No** |
| Head summaries (`L33`–`L151`) and coverage comments | A `CR-112` paragraph; about a dozen `<!-- CR-112: … -->` | **No** |

### (b) Canon lines two drafts would both rewrite, and who goes first

| Line | Drafts | Order |
|---|---|---|
| `L216`–`L224` | `CR-108`, `CR-112` | `CR-108` first, after its Impact note is corrected; `CR-112` adds Sonoma and the miss |
| `L228` | `CR-110` (what the two say), `CR-112` (Castro below the hill) | `CR-112`'s sentence comes first in story time; write both together |
| `L230`–`L232` | `CR-108` (convention), `CR-109` (franchise OPEN), `CR-112` (signs last) | `CR-108`, `CR-109`, then `CR-112` |
| `L247`, `L257` | `CR-108`, `CR-110`, `CR-112` | `CR-108`, `CR-110` (the sale), `CR-112` (the motive, one clause) |
| `L280`–`L285` | `CR-108`, `CR-109`, `CR-112` | `CR-108`, `CR-109`, `CR-112` |
| `L351`, `L353`, `L358` | `CR-109` (army, Castro, instalments), `CR-108` and `CR-110` (Sobrante), `CR-112` (Soscol, Benicia, Council seat) | Sobrante and Soscol must be one sentence written once |
| `L353`/`L385` | `CR-109` `D-20` and `CR-112` `D-3` both write Castro's death | `CR-109` writes the year and succession; `CR-112` the month, cause, grave. Better: one sentence, here. `CR-109` marks month and cause `MODEL`; `CR-112` fixes them |
| `L361`, `L390`, `L398` | `CR-111`, `CR-112` | Same pass (B3) |
| §17 | `CR-108` (`L872`–`L878`), `CR-112` | `CR-108` first |

### (c) What cannot be integrated until a sibling is

- All of §A3–§A6 until `CR-108` (the customs house, Providencia, the table).
- §A7.1's death until `CR-109` (`D-20`, Marcus's succession).
- §A7.2.1 until `CR-110` (F7). §A7.3's Soscol until `CR-110` A1.3 and `CR-108` §A7.3.
- §A7.2.3 and the guest of 1856 until `CR-111`.
- And the reverse: `CR-108` §A5.6 and `CR-111` §A3.1, §A3.2, §A3.5, §A4 cannot be integrated until `CR-112` (B3).
- `CR-110` is on another branch and has no file here; the register entries will fail the standalone check until it is merged.

### (d) Decisions and OPEN items that still need the author

1. Which layer to cut at Alvarado's death, and whether "the Republic kills him" stays (S1).
2. Whose misreading the library is (S2), and whether Vallejo gets the statehood argument.
3. The crossing of 1886 against Julian's birth and Noe; who presides on 31 May 1886 (S4).
4. Whether the letter points at 1863 (S5).
5. Vallejo "signs last" (S7). Vallejo's trade (S8).
6. Soscol: ledger entry or not; Mare Island; Benicia between 1846 and 1852 (B2, M7).
7. Whether Martina Castro de Alvarado and Joaquín de la Torre are registered (M11).
8. Listed OPEN and still open: the gunboat's year; the President of California 1867–86; whether Elias reads the memoir; the letter's wording; the unverified points.
9. Not listed as OPEN but open: who appoints Alvarado to the Council in 1852; the year of the Soscol act; where the memoir goes after Vallejo's death in 1890.

### (e) Ledger, registry and canon_facts entries the draft does not list

- **Ledger, amended:** `C-1861-PROTECTOR`. Its `open` field reads "Exact instruments **[OPEN]**"; the draft fills California's (the President's assent on the houses' advice). Its `quote` is the sentence at `L479` "The Council invokes Article XIV with formal assent from both member governments and appoints Elias Protector for one year." The integrator must leave that sentence and the three other quoted sentences of `L479`/`L622`/`L650` word for word, or `ledger.py check` fails. `C-1856-ART-XIV` agrees with `D-36` (the member *government* assents to an appointment; the legislature only renews); cite it.
- **Ledger, quotes to protect:** `C-1852-CONSTITUTION` and `C-1852-SUPERINTENDENT` quote `L282` and `L351`; `C-1855-FIRST-MINISTER` quotes `L390`.
- **Ledger, new (author to decide):** the Soscol settlement act; the conveyance rule as a `law`.
- **Registry:** notes also for `CT-SUTTER` (refused the act Vallejo gets), `CT-FREMONT` and `CT-KIT-CARSON` (Gavilan as seen from below), `CT-MARCUS-I` (named by Castro himself), `CT-PABLO-DE-LA-GUERRA` (the customs house in 1844), `CT-ELIAS` (the crossing of 1886; the day late), `CT-JULIAN-MOTHER` if she advises against the crossing, `CT-ROMUALDO-PACHECO` if he is on the platform in 1886. The Registry count stays 485 (486 with `CR-110`) unless M11 is taken.
- **canon_facts:** the five `add_person` entries are well formed (`died_month` and `born_approx` are existing fields). Missing: a guard on the deliberate departure. The draft says Alvarado's death "must not be 'corrected' later"; a person record alone will not catch "Alvarado dictates his history in 1876". Add an `add_forbidden` for it. Consider `add_event` entries for the crossing of 1886 and for Vallejo's last year in office (1867), since later CRs will write around both.
- **Other files AGENTS.md requires:** `change_requests.json` (entry with `facts`), `historical_background.md` (all *Hist.* material and each divergence, above all Alvarado's death), `character_bible.md` (nine notes at least), the `AGENTS.md` canon paragraph, coverage comments, `sync_master_storyline.py --write`.

### (f) Size

Alone, and after its siblings: about 25 storyline passages touched, 40 to 50 sentences added, none retired; no workbook; one or two ledger entries; five fact records; a dozen character notes; 80 to 120 lines of `historical_background.md`. That is a full working session, and most of the risk is in the ten lines three drafts share. As part of a five-draft pass it is the smallest of the five in canon weight and the largest in pages. Before that pass: an hour to clear B1, a decision on B2, and the author's answers to (d) 1–6.

## 7. What works

- **The premise is exact and testable.** "Each man keeps what history took from him, and loses something history let him keep." Three of four pass it in a sentence.
- **Frisbie.** "There is no occupation, so there is no Frisbie." The plainest effect of the Republic in the draft, and it costs one line.
- **Pico's deeds.** A promise of 1846 the reader can check in one life. It is also the right size: he ends "rich and diminished, not ruined".
- **Castro.** "I was never yours. That is why they believed me." It binds La Brea, the hairline of 1847 and the testimony of 1851 across three drafts with six words each.
- **The miss.** Being wrong about the eighth day, and Castro saving it for sixteen months, makes Gavilan a scene instead of a repeat. "I counted them too."
- **Elias leaves out Pico's fourth sentence, aloud.** The one invented act at Providencia, and it is in character and dangerous.
- **History's gaps are used, not overwritten.** "Somebody went up the hill … History does not say who." Canon's verbs ("helps persuade", "brings reports and offers advice") are kept literal.
- **The asking chain** (S1), once thinned.
- **The requiem at San Carlos.** Two old men in the front pew "days after the state they governed has ceased to exist". It needs nothing added.
- **Sources.** The "still not verified" list is honest and specific, and almost everything marked verified is.
