# Fresh-Context Review — CR-105.md (Revision 7)

- **Reviewed:** 6 December 2026, branch `draft/cr-105`, commit `abdeb94`. Fresh context; no writer's notes.
- **Coverage.** Read whole: `AGENTS.md`, `docs/authority-and-scope.md`, `docs/success-contract.md`, `CR-105.md` (revision 7, with `## Canon tensions`). In `master_storyline.md`: every line `## B` targets and L292, L511, L556–L568, L581, L638, L715, L738–L748, L796–L822, L876, L899–L907, L975–L999, L1027–L1039, L1111–L1116, L1257, L1281, L1307–L1331, L1374, L1415, plus searches for Jolo/Sulu/Tausug, Armistead, the Auxiliary, Huntington's line and every railway mention of 1865–1895, Donner, the Sierra line, the retirement age and who knows Silas's parentage. Bible entries read: Silas, Abigail, Soberanes, Armistead, Pacheco, Paz Dizon, Tate (lines), Logan Turner (head). `CR-071-E-preparation.md`, `CR-074.md`, `CR-092.md`, `CR-029.md` and the other dependent CRs were read by targeted search, not whole. `canon_facts.toml`, the registry and the ledger were checked by script.
- **Not read:** the previous `CR-105-review.md`, `outputs/sessions/`, any diff of `CR-105.md`. Two commit subject lines were seen (HEAD, and one returned by a `git log -S` on the storyline); no diffs.
- **Not verifiable here:** the historical claims (Jolo's wall in 1876–77, Spanish regimental returns, fan-tan's mechanics, the Magbanua family of Iloilo, Sulu raids on the Visayas) are judged from general knowledge; no source was consulted. Canon gives no opening date and no California routing for Huntington's line, no officers' retirement age below "senior officer", and nothing on who garrisons Sulu after 1878.

## Verdict

**Ready after fixes.** Blockers 2, Should fix 11, Minor 10. Both blockers are one-sentence wording changes inside `D-34`. Nothing in revision 7 breaks protected intent, the Donner knowledge chain, or a ledger quote.

## Mechanical checks

- `preflight.py --draft`: exit 0; 0 errors, 1 warning (`CT-LYDIA-MERCER` added under Fact changes and not yet in the registry; lands at integration).
- `cr_facts.py preview`: exit 0; 1 fact change (`add_person`), no canon passage states an old value, canon lint clean; 8 findings, all the unknown ID `CT-LYDIA-MERCER` inside the draft itself.
- **Simulation of `## B`** (31 blocks, in memory, then in a scratch copy of the repository):
  - Every `Replace:` string occurs exactly once, on the line its heading names.
  - The storyline gains 16 lines (8 new paragraphs) and 18,395 characters.
  - Each new paragraph opens with its own label (after its comment). No label is left at the end of a paragraph; no label is duplicated adjacently by an insertion (the repeated `APPROVED — CR-029` in L802 and `APPROVED — CR-085` in L1929 are already in canon).
  - Every pre-existing sentence keeps its governing label except the fifteen the CR means to change: L1039 (one sentence), L1611 (two), L1733 (five), L1929 (one), L1931 (three), L1953 (one), L1983 (one), all PROPOSED to APPROVED as `D-9`, `D-12`, `D-27` and Canon tensions say. Two sentences are reworded and not relabelled (L1374 "meet as brothers", L2073).
  - The bare `**[APPROVED — CR-029]**` after the L802 sentence correctly re-governs "In 1878 a compact…"; "Their Tausug text" still refers to the compacts.
  - Ledger: all quotes on touched lines (L568, L740, L802, L903, L991, L1037, L1113, L1281, L1308) still match; `ledger.py check` on the simulated text: 396 commitments, 0 problems.
  - `lint_canon.py` on the simulated text: clean.
- Unverified label: L1733 "The legal cure gives the friendship institutions that can outlast it" is relabelled `APPROVED — CR-021`; the sentence is found in `CR-022.md`'s record and not in `CR-021.md` (M9).

## D-34 to D-38

### D-34 (the Philippine account) — sound after the stated fixes

Replacement wording for the three paragraphs after L802 (B1, B2, S1–S7 applied; the APPROVED middle of the third paragraph is unchanged):

> **[PROPOSED — CR-105]** Armistead's regiment goes out in the autumn of 1876, by rail from New Orleans across Texas and up the valley to the transports at Mare Island, and by sea to Honolulu, Apra and Manila. Silas Pruett is twenty-five, and he sees his father's country for the first time from a troop train that stops an hour at Sacramento. At Manila Pacheco reviews the regiment on the Luneta and sends it south within the month. Jolo is a walled town half built, which the Spaniards took in February, on an island they never held beyond rifle shot of the wall. The garrison the regiment takes over is Filipino infantry whose Spanish officers go home with the flag; the men are offered Pacifican pay to stay, and most stay. They are handed over on a muster by company and number. Silas is given two companies of them with his own Texans, and his first sergeant among them, Hilario Magbanua of Iloilo, teaches him the men's names and which villages they come from. He has them by heart at the new year.
>
> **[PROPOSED — CR-105]** The war is fought at the wall and on the road to the springs. Men who have sworn to die come into the market one at a time with a blade under a load of fruit. Silas has watched faces since he was eleven, and in theirs he sees nothing. In September 1877, with Armistead and his major down with fever, the blockhouse at the springs is cut off for nine days. The road to it lies open and unwatched, and Silas does not take it. He takes his three companies along the shore by night and comes on the besiegers from the side of the sea. He brings out the blockhouse's garrison and its wounded and loses eleven men, Sergeant Magbanua among them. The regiment expects an order against the villages on the road back, and he gives none. On the return of the dead he writes the eleven names across the column for the numbers, Magbanua's first, and the regiment reads its dead by name from that sheet every year after. Pacheco names him in the dispatch and puts him in for a majority, which reaches Jolo at the new year.
>
> **[PROPOSED — CR-105]** The parleys begin that autumn. The Chinese traders of the town sell to every house on the island and are the only men who pass the wall freely. Silas sits in their back rooms through the rains, loses a little at fan-tan, and sees whose credit they take and whose they refuse. **[APPROVED — CR-105]** He commands the escort at the parleys of 1877 … part civilly. **[PROPOSED — CR-105]** At the third parley one of the three looks across the room at the escort's captain and laughs. Silas leaves Jolo in 1879 with a majority, a fever that returns each autumn and a stake won at cards on the Manila steamers.

The source of the stake is the author's to choose; the only constraint is that it is not fan-tan (B1). "Mare Island" is one routing that makes the Sacramento stop possible (S1). The inserted L802 sentence should name the colonel (S3).

### D-35 (Soberanes at Jolo) — sound as written

He is a naval officer in canon (L876: "Lieutenant Rafael Soberanes, twenty-five and at the academy between cruises"; bible: "Manila gunnery service in 1873", PROPOSED), so "naval aide" fits and thirty is right for 1877. Vladivostok in February 1878 (L822, PROPOSED) is reachable only if the three parleys and the interpreters' month fall in the autumn of 1877; the D-34 rewording "The parleys begin that autumn" keeps that. The acquaintance changes nothing at L993, in 1888 or in the sealed papers, and suits L1331 ("in Soberanes's own hand"). Two optional points: M1 (rank) and M2 (bible relationship line).

### D-36 (Armistead as colonel) — sound as written on the page; fix the planning text

The page settles more than the decision records, and the record should say so: Armistead is in the Auxiliary and a regimental colonel by autumn 1876; his regiment travels by Apra (which fits the bible's legacy "Guam, Luzon and Yokohama appearances"); and through the already approved L903 sentence "In 1879 his regiment is brought back from Jolo to California" his regiment is in California from 1879. None of this touches the bible's OPEN items (enlistment motive, transfer terms, households). Two sentences of `A10` do, and should go (S9): "a Virginian who has brought his survivors across the world to keep them together" settles the motive the bible says "is not yet settled", and "the idea of the inland command five years before Sherman proposes it" claims for Silas what L903 gives Sherman ("At Sherman's request").

### D-37 (the record and the allegiance) — sound after the stated fix

- L740, "He swears allegiance to the Confederation with the commission": sound as written. It parallels Ward at L907 ("he swears allegiance to the Republic at San Francisco") and answers how a Texan sits in the Regency Council. Keep it to him alone: whether an oath by itself makes a citizen is `PROPOSED — CR-074` (L907) and the Auxiliary's terms are OPEN for Armistead, so strike `A8`'s "like half the Auxiliary" (M5). He stays "raised a Texan" (L2073); the page never needs to call him a foreigner.
- L901, "Of the officers the board fails he is the one whose record nobody disputes": a verdict, and a superlative by negation of the kind the author declined. Replace with an act the paragraph already contains:

> **[PROPOSED — CR-105]** The officers who ask the exception for him cite his record: the hut at New Orleans, the springs at Jolo, the dispatch of 1877 and a majority at twenty-six.

With this the record explains why the grievance "has his face" and why, after Sherman's refusal, "the old army has no one else"; it does not replace L987's faction ("Confederate association, Auxiliary careers and Southern works") or CR-071's unintended consequence, and it should not be read as the legal ground of the Truce.

### D-38 (the decline) — sound after the stated fixes

Replacement for the new paragraph after L1113 (S10, S11, S6 applied):

> **[PROPOSED — CR-105]** The camp below the pass is the last thing of the kind Silas does. Since 1882 every new commission has passed the board, so no young officer who comes to the inland command has failed anything, and none owes his rank to Silas. As the old army's officers reach sixty-eight and the men who came back with him from Jolo go to their grants, examined officers take their places, and by 1900 most of his captains are strangers who salute him: at that year's review he greets the sergeants by name and has two captains named to him. He goes out to the posts less each year. The fever comes back every autumn and he treats it as the regiment did at Jolo, with quinine and whisky. He sits oftener at the faro bank and less at cards. He keeps the companies' school and the January roll.

Replacement for the L1281 sentences (S12):

> **[PROPOSED — CR-105]** It is Tate who asks for the name, in person, and Silas does not ask the man who has kept Donner for nineteen years what his board means to do with it.

## Blockers

- **B1. `## B` L802, third paragraph: "a stake won at fan-tan".** Conflicts with the CR's own approved rule after L903: "What he wins at cards he loses at the faro bank and the Sacramento track, the games no reading of men can beat." Fan-tan is a banked game of pure chance, the same kind as faro, so a stake won at it over two years contradicts the calibration of `D-4`/`D-10`. It also undoes `A11` ("he stops playing men and starts playing a bank"). *Fix:* he loses a little at fan-tan and watches the credit; the stake comes from cards (wording under D-34). Change `A8` ("the stake from Jolo" is fine) and `A10` ("where his stake for Virginia City comes from") to match.
- **B2. `## B` L802, third paragraph: "The peace is made in the same months."** L802 dates it: "In 1878 a compact with the Sultan of Sulu, and separate compacts with the datus who hold the real power, settle the south." The months of the springs are September 1877 and after. *Fix:* "The parleys begin that autumn."

## Should fix

- **S1. L802 first paragraph: "by rail from New Orleans across Texas to San Francisco" with "a troop train that stops an hour at Sacramento".** Canon has only the treaty (L738: "gives Huntington's line a route across Texas to New Orleans") and, by 1871–72, travel papers extended "to the railway and the Gulf ports" (L755); the CR rightly lists the opening by 1876 as a new premise. But a southern line to San Francisco does not pass Sacramento, and canon gives no routing. *Fix:* name a routing that does ("up the valley to the transports at Mare Island"; Mare Island is in canon at L876), and add the routing to Canon tensions.
- **S2. L802 first paragraph: "on an island the Spaniards took in February and never held beyond rifle shot of the wall".** L802 says "Malcampo's capture of Jolo", the town; "took the island" and "never held" contradict each other. *Fix:* "which the Spaniards took in February, on an island they never held beyond rifle shot of the wall."
- **S3. L802 inserted sentence: "A regiment of the Atlantic Auxiliary relieves the Spanish garrison" against the new paragraph's "the men are offered Pacifican pay to stay, and most stay".** The rank and file is not relieved; and the reader meets "Armistead's regiment" a paragraph later without being told it is the same one. The kept-on Filipino companies do fit "inherits a Spanish garrison". *Fix:* "Colonel Armistead's regiment of the Atlantic Auxiliary takes over the Spanish garrison at Jolo, and Captain Silas Pruett is among its officers." (`D-36` is approved, so the name can stand in the APPROVED sentence.)
- **S4. L802: "Their returns list them by number" and "The Spanish form for the return of the dead has a column for a number".** An unverified claim about Spanish army paperwork (not under *Hist.* in the CR, and A10's "The Spanish knew numbers" leans on it); Spanish regiments kept name sheets. It also presents reading the dead by name as new, when the Realm already has it (CR-074: the roll "opens with the dead of Olompali, by name"; CR-049). *Fix:* make the numbering the handover's, which is the story's own invention ("They are handed over on a muster by company and number"; "he writes the eleven names across the column for the numbers").
- **S5. L802 second paragraph: "Pacheco promotes him major" and L901 "a majority at twenty-six".** L802: the Organic Act "vests authority in the Providentor's office", and `A10` itself says every commission "carries the Providentor's signature"; a Governor-General can recommend, not promote. Born "late in 1851" (L292), Silas is twenty-five in September 1877 (canon's year-difference ages, as at L740, would give twenty-six). *Fix:* "Pacheco names him in the dispatch and puts him in for a majority, which reaches Jolo at the new year." That makes twenty-six exact and keeps him "the escort's captain" at the third parley. Correct `A8` ("a relief commanded … at twenty-six").
- **S6. L802 second paragraph: "and does not receive him at Manila."** Nothing on the page gives a reason, and the reason in `A10` ("knows whose son the Texan is") is a new premise not listed under Canon tensions. Canon says only that "Elias withholds his name from both sons" (L876) and that by 1882 the officers can ask an exception; who knows in 1877 is not stated. *Fix:* cut the clause (as in the D-34 wording), or keep it with a motive canon already has (L802: "His contempt for the Chinese is the Sacramento faction's"), and in either case add "who knows the parentage, and from when" to Canon tensions or OPEN.
- **S7. L802 third paragraph: "through two rainy seasons" and "he saw in an afternoon what the men with the grammars needed a month to find".** By the parleys of 1877 he has had one season; and an afternoon contradicts the months of watching the traders' credit two sentences earlier. The clause is also a verdict (see Literary check). *Fix:* "through the rains"; end the paragraph at the stake.
- **S8. L802 against L1039, and `A10` "This is the custom he 'brings from the Auxiliary's veterans'".** The sheet of eleven explains reading the dead by name. It does not explain the censure, which is what "the custom" grammatically is at L1039 ("a living man whose deed is read among the dead has been read out"), nor CR-092's "oldest censure, older than the Act". The two do not conflict: a living name read from a list of the dead is the censure's logic, and 1877 is older than 1888. *Fix:* in `A2`/`A10` claim only the reading by name for Jolo and leave the censure's first use unstated; no change to L1039.
- **S9. `A10`, Armistead and Pacheco (planning text).** Strike "who has brought his survivors across the world to keep them together" (bible: motive "not yet settled") and "which is the idea of the inland command five years before Sherman proposes it" (L903: "At Sherman's request"). Correct "a senator at Sacramento … until 1899": the chambers "sit at Thalassia" (L1611).
- **S10. New paragraph after L1113: "As the men who came home with him from Jolo reach their age … by 1900".** The only age canon gives is sixty-eight for a "senior officer" (L1056); officers of 1877 are in their forties and fifties in 1900. The old army's men of 1861–65 do reach sixty-eight from the 1890s, and CR-071 E1 has the veteran battalions pass to the garrisons "on land grants". *Fix:* "As the old army's officers reach sixty-eight and the men who came back with him from Jolo go to their grants".
- **S11. Same paragraph: "has failed anything or owes him anything".** The CR's own Tate, commissioned after 1882 and Silas's adjutant at twenty-one, owes him "the stake for Tate's first Sacramento election" and a silence. *Fix:* "and none owes his rank to Silas." The claim itself is consistent with canon: the inland command is "the command of the reserves" (CR-071 K-2), post-1882 reserve officers are examined by construction, Tate is one, and L1374's examined commander of 1913 becomes the end of the process.
- **S12. L1281: the PROPOSED sentences follow "lends the crisis his name" and then say "Tate asks him for the name"; "does not see … until it has".** The asking is told after the lending, and the earlier half of the paragraph has already revoked the licence. "Has never watched one as he watches a stranger" explains the failure instead of showing it. "The man who has kept Donner for nineteen years" does state the motive by apposition; that is the right amount, and "privately ashamed" still fits. *Fix:* the single sentence under D-38.

## Minor

- **M1.** L802 "Lieutenant Rafael Soberanes": the same rank as in 1872 (L876), three months before he is a chief of staff (L822). The bible holds "exact early commissions and promotion" open; "the commissioner's naval aide, Rafael Soberanes" avoids settling it.
- **M2.** Impact notes: Soberanes's bible "Relationships" line needs Silas (acquainted from 1877), not only "what they learn at Donner".
- **M3.** L802 "Silas comes home in 1879": he has never lived in California. "Leaves Jolo" or "comes back".
- **M4.** L802 "with Armistead down with fever": the colonel's fever does not remove the lieutenant-colonel or majors. The officer shortage after the Spanish leave explains a captain with three companies; "with Armistead and his major down with fever" closes the rest.
- **M5.** `A8` "like half the Auxiliary": settles the Auxiliary's oath for everyone; strike.
- **M6.** "Hilario Magbanua of Iloilo": no collision with the storyline, bible or registry. Outside canon the surname is that of Teresa Magbanua of Pototan, Iloilo (born 1868) and her brothers; a reader who knows it will assume kinship. Accept it knowingly or pick a less marked Hiligaynon surname.
- **M7.** "Treats it as the regiment did, with quinine and whisky": compatible with "he never drinks while he plays" and with L1281's "declining into drink". Note for the bible that CR-076 gives the forces "no spirit ration"; this is medicine, and the Auxiliary's own habit.
- **M8.** `A10` "Pacheco, forty-four" in the autumn of 1876: born 1831 (`canon_facts.toml`), he is forty-five from 31 October. Not on the page.
- **M9.** L1733: "The legal cure…" relabelled `APPROVED — CR-021` could not be traced to CR-021 (the CR says the same). Check at integration.
- **M10.** L2073 impact note "and his name at Jolo": fine if D-34 is approved; with S7's cuts it is the only place the record is summed up, which is enough.

## Literary check

**Direction 1, the sense at work.** Met. Revision 7 adds four uses, all acts or perceptions: the open road he does not take; the faces in which he sees nothing; the traders' credit; the datu who catches him looking. The last is the best line of the account, because a Tausug reads him back.

**Figurative card-game uses left in the insertions.** Three outright: "It is a game with no one across the table" (L901); "The crown is a hand he cannot win, and he folds it" (L1308); "to pay the one debt he owed" (L1374). Three borderline: "took at hazard" (after L903); "To hold a paper and call nothing" (L1029); "had not read her" (L1374). Revision 7 adds one borderline, "has never watched one as he watches a stranger" (L1281), removed by S12.

**Direction 2, the record.** Sufficient by 1882 without a paragon, once three sentences go: a Field before witnesses at nineteen, a relief commanded and a dispatch at twenty-five, a majority at twenty-six; by 1887 the slide and Sherman's refusal. At Jolo he does nearly everything right in three paragraphs (relief, restraint, the names, the three houses); what keeps him human is the eleven dead, the faces he cannot read and the credit that goes to the interpreters. The three sentences that tip it into advocacy are the narrator's, not the facts: "It is for the springs that the old army knows his name"; "the one whose record nobody disputes"; "he saw in an afternoon what the men with the grammars needed a month to find".

**Direction 2, the decline.** Caused: yes, and the structural cause (examined officers replace his men under the rule of 1882) is the strongest thing in revision 7, because nobody intends it. Staged: only in summary ("less each year", "oftener", "by 1900"). The paragraph has no event between 1894 and 1906. The CR's own set-piece list has the missing one: a review at which he knows the sergeants' names and not the captains'. Put that fact in the storyline (D-38 wording); it shows the gift idle without contradicting "he does not forget a name" or the coxswain of 1909. The failed read of 1906 works once it is an unasked question.

**Direction 3, a way into the Philippines.** Partly. The paragraphs are a way into the Sulu war and the garrison, from the wall. They do not show the Philippines of L800–L802: the sale the islands paid for, the end of forced labour and the monopoly, the examinations, the friar lands. Manila gets one sentence. If the author wants Silas to carry more of it, his weeks in Manila in 1876 are the place, in one or two sentences, in exchange for cuts elsewhere.

**Agency of the Filipinos, Chinese and Tausug.** They act, mostly without stated reasons. The soldiers choose to stay for pay. The traders give and refuse credit, for trade. The besiegers leave a road open; three datus hold a room; one laughs. Canon's own weight for the Tausug stands and is not taken from them: the interpreters reach the three names independently, and the compacts' Tausug text is still authoritative. But nobody in the three paragraphs is given a reason of his own. Two cheap additions would change that: why Magbanua, a Visayan, soldiers at Jolo (the Sulu raids on the Visayan coasts in his boyhood are a historical reason, to verify in Warren), and what the three datus want from the parleys.

**Sentences that state a theme, pass a verdict or read as epigram** (PROPOSED text of revision 7):
1. "at Jolo he finds that a man who has already decided shows nothing at all" (a maxim restating the sentence before it).
2. "It is for the springs that the old army knows his name."
3. "and the knowledge that he saw in an afternoon what the men with the grammars needed a month to find" (a list of things that ends on an abstraction).
4. "he is the one whose record nobody disputes: …" (verdict, then a triad after a colon).
5. "Lydia Mercer's ledger has the losses year by year, and no one else keeps a record of it" (epigram as paragraph close; the ledger's losses are already told after L903).
6. "has never watched one as he watches a stranger" (explanation).
7. "The camp below the pass is the last thing of the kind Silas does" and "What is left to him is…" (summary; tolerable in a synopsis, one of the two is enough).

**Beats told twice.**
- The decoy read: lit boats at New Orleans, the open road at Jolo. The same inference twice; acceptable seven years apart, but the Jolo sentence should be an act ("does not take it"), not a second explanation.
- The withheld order: Jolo ("he gives none"), Donner ("he does not give it"), the Bread March ("his officers want the camp fired on"), Kāneʻohe. Jolo makes four. It helps the public's belief in his restraint at Donner; it costs Donner some of its singularity. The author's call.
- Names: New Orleans, Magbanua's lesson, the sheet, L903, the roll, the coxswain. A motif, at its limit.
- The fever: "a fever that returns each autumn" (L802) and "The Jolo fever comes back every autumn" (after L1113), nearly word for word.
- The Bench taking the Field's finding: told as fact (the report credits the interpreters) and again as his "knowledge".
- The record: recited at L802, L901 and L2073.

**Proportion (characters).**
- L802: 2,329 before. After: 2,540 in the paragraph itself, plus three new paragraphs of 999, 1,207 and 1,246 (3,452). Canon's whole Philippine account of 1869–1883 (L796–L802) is about 5,150; one captain's three years add about 3,660, or 71 per cent. The cholera and the Municipal Ordinance get five sentences.
- L903: 1,568 before. After: 2,386, plus two new paragraphs of 1,367 and 1,428 (both already approved).
- The CR adds 18,395 characters to the storyline, about 1.5 per cent of it, for one secondary character and his household; revision 7's PROPOSED text is about 4,400 of that.
- Judgment: out of proportion at L802 only. The D-34 wording above is only about 140 characters shorter (3,175 against 3,311, comments excluded); another 300 could go with the troop-train sentence or "He has them by heart at the new year" if the author wants the weight back on the islands.

## Holds up

- The road out is plausible: L755 has the travel papers extended "to the railway" in 1871–72, and Honolulu, Apra (L802: "a naval administration at Apra Harbour") and Manila in the autumn of 1876 fit the sale.
- Filipino infantry kept on at Pacifican pay is a good reading of "inherits a Spanish garrison and a war".
- No campaign of extermination is implied: the regiment's expectation is refused, and nothing says a reprisal was ever carried out.
- Soberanes writing "an officer of the escort" is exactly his bible voice.
- The inland command hollowed by the rule of 1882 fits L903, CR-071 E1/K-2 and L1374, and gives 1913 a cause.
- Knowledge: Silas learns nothing about the true report before 1912; Lydia never learns of the shot; Tate signs nothing; Julian's question of 1928 is untouched.
- The sergeant's name collides with nothing in canon, and the Dizon link is gone.

## To integrate

1. Author's word on `D-34`, `D-37`, `D-38` with the wordings above; choose the stake's source (B1) and whether Pacheco's snub stays (S6).
2. Apply B1, B2 and S1–S7 in the L802 blocks; S3 in the APPROVED L802 sentence; the L901 sentence; the paragraph after L1113; the L1281 sentence.
3. Correct `A8`, `A10` and `A11` to match (ages, the stake, Armistead's two clauses, Pacheco's Senate seat, "like half the Auxiliary", the custom's scope).
4. Add to Canon tensions: the line's routing by Sacramento; who knows Silas's parentage in 1877; that a Governor-General recommends and the Providentor commissions; what `D-36` settles about Armistead by implication.
5. Re-run `preflight.py --draft` and `cr_facts.py preview`; re-simulate `## B`.
6. Integrate: storyline, register entry with `facts`, `cr_facts.py apply`, registry (`CT-LYDIA-MERCER`), bible notes (Silas, Lydia, Tate, Madsen, Kiyoshi, Abigail, Soberanes with M2, Armistead with the OPEN items kept, Pacheco), `AGENTS.md`, CR-101's open item; check the L1733 label (M9).
7. `sync_master_storyline.py --write` and `--check`, `validate_character_docs.py`, `preflight.py --integration`.
8. Before any datu is named or the town described in prose: the Sulu sources the CR lists, the Spanish returns (S4) and the Magbanua name (M6).
