# Fresh-Context Review — CR-105.md (Revision 6)

- **Reviewed:** 6 December 2026, branch `draft/cr-105`, commit `38abc65`. Fresh context; no writer's notes.
- **Read:** `AGENTS.md` (whole), `docs/authority-and-scope.md`, `docs/success-contract.md`; `CR-105.md` revision 6 (whole, with `## Canon tensions`); in `master_storyline.md` every line `## B` targets and L292, L511, L519–L525, L556–L568, L581, L638, L715, L736–L748, L798–L807, L820–L822, L876, L897–L907, L968, L975–L999, L1027–L1039, L1111–L1116, L1257, L1281, L1305–L1331, L1372–L1374, L1733, plus whole-file searches for Pruett, Eyre, Mesilla, Auxiliary, Jolo/Sulu/Tausug, Sierra line, snowshed, Donner, Bread March, inland command, Kansas/passes, Sacramento, coxswain/Tanabe; `character_bible.md` (Caleb, Silas, Kiyoshi, Rev. Merritt, Abigail Merritt, Logan Turner, Armistead); CR-061 (C0a, C2, C7, Part I "Mesilla", the integrated §10 text); CR-071 Part E (E1, E9.1, K-2); CR-092 A1; CR-074 (D13, J1, Part J item 4); CR-021 (the 1928 row); by search only: CR-015, CR-016, CR-022, CR-029, CR-039, CR-062, CR-063.
- **Ran:** `preflight.py --draft`, `cr_facts.py preview`, an in-memory simulation of all 28 `## B` blocks (written to a temporary directory outside the repository), the commitments ledger's `check` against the simulated text, `lint_canon.py --only` on the simulated text.
- **Not read:** the previous content of this file, anything under `outputs/sessions/`, the git history or diffs of `CR-105.md`. Not read in full: CR-029, CR-039, CR-063, CR-089, CR-101, `character_registry.json`, `canon_facts.toml` (searched or covered by the tools). The bible entries for Tate, Madsen, Soberanes and Victoria were not re-read; `D-1`–`D-27` were re-tested only where revision 6 touches them.
- **Cannot be verified from the files:** when the Sierra railway and its Donner snowsheds are finished (canon has a snowshed there in October 1887, L993, and an unfinished railway in 1861, L448); whether Rev. Merritt's mission survives 1851–1879; where the Atlantic Auxiliary serves in 1876–79 (canon leaves it open, see S4); whether Sacramento is its county's seat.

## Verdict

**Ready after fixes.** 3 blockers, 9 should-fix, 12 minor. None of `D-28`–`D-33` fails on its idea; three need a sentence rewritten before they count as approved, and half of `D-31` (the deputation) is not sound as written.

## Mechanical checks

- `preflight.py --draft`: exit 0; 0 errors, 1 warning (`CT-LYDIA-MERCER` is added under Fact changes and is not yet in `character_registry.json`; both must land in one commit).
- `cr_facts.py preview`: exit 0; one fact change; no passage in canon states an old value; canon lint clean on 4 files; 8 findings in the draft itself, all the same expected one (unknown ID `CT-LYDIA-MERCER` until the registry entry exists).
- **Simulation:** 28 blocks, every `Replace:` string occurs exactly once (L523, L568, L740, L802, L901, L903 ×3, L991, L993, L1029, L1035, L1037, L1039, L1116, L1281, L1308, L1374 ×2, L1611 ×2, L1733, L1929, L1931 ×2, L1953, L1983, L2073). Four new paragraphs (after L740; two after L903; the 1912 paragraph split from L1374); each opens with its own label. No label is lost at the end of an insertion, none is duplicated adjacently, no double spaces.
- **Labels:** every existing sentence keeps its label except the declared promotions: L1039 (reading out), L1611 (Tate's two sentences), L1733 (the ledger sentence; "His bloc splits and he abstains"; the three sentences after it restored to APPROVED — CR-021), L1929 (both clauses of the Tate sentence, "it is his last fight…" included), L1931 (three Tate sentences), L1953, L1983. CR-021's 1928 row confirms the five-year term, the quota review, the half-and-half delegation, the audit and "mooted before judgment"; "The legal cure gives the friendship institutions that can outlast it" is a paraphrase of that row's "LEGAL: the cure" and is not there verbatim.
- **Ledger:** 396 commitments, 0 problems against the simulated text (0 at baseline).
- **Lint:** `lint_canon.py --only` on the simulated storyline is clean.
- Three seams the tools cannot see are S2, S5 and S7 below (a pronoun that changes antecedent, a "that year" that hangs on a PROPOSED sentence, "His other gift" before the first).

## D-28 to D-33

### D-28 — How Henry Pruett dies: **sound after the stated fix**

Holds: a captain as commissary is right for the rank, and "requisition" is canon's own word (L523 "comes to requisition it"). Eyre's men are "across the mill road" in CR-061 Part I. "Under no flag" fits the April resolution ("to treat with Richmond's forces and not fight them", L523) and leaves Caleb's flag order untouched. One of "a dozen men" lost. The false return fits "both prefer to forget it", and nothing in canon says what San Antonio was told.

Needs fixing:
1. **Caleb was not there (B1).** L523 "finds him and keeps his watch"; CR-061 Part I "Caleb finds Pruett among the dead" and Eyre "has no orders to fight and no orders not to", which he would have had with his general at the mill; A9 itself says "before Caleb comes up". At L568 Caleb answers the boy as an eyewitness.
2. **"Shot before he had spoken" moves the trigger.** Canon's volley is fired "when the Texan wagons come up to the mill" (L523; "come up to the doors", CR-061). A man shot before he can speak, riding ahead to talk, reads as a volley fired at him, which makes a historical officer (Eyre) fire on a parley. Keep the wagons as the trigger.
3. "Because he does not think that men who came to the valley to buy flour will fire on him" reports a dead man's thought. State the ground he had instead.

Replacement at L523:
> He is the rear guard's commissary, and the requisition is his. When he sees the Californians across the mill road he rides on in front of his wagons to talk, under no flag and with the paper in his hand: they are his government's suppliers, and they came to the valley to buy flour. The volley is fired as the first wagon reaches the mill doors. He is hit in it and dies in the mill yard. The Texan return gives him as lost on the retreat, and the column's report names no one.

Replacement at L568:
> Caleb, who came up after the firing, tells the widow what Eyre's men told him, with the boy in the room: that her husband rode in front of his wagons to talk, with a paper in his hand, and fell in the first volley. The boy asks whether his father could see the face of the officer across the road. Caleb says that at that distance he could.

The boy's question is possible for an eleven-year-old of 1863 and nothing in it is out of period. Note what the answer does: he *could* see, so the lesson the compass draws ("men he had not looked at") is that Pruett did not look, not that he could not. That works, and it is better left unsaid, as it is. San Antonio will have had the story from the rear guard's survivors since the autumn of 1862; the scene does not need the family to hear of the shooting for the first time, and L568's own "the men whose soldiers killed the father who raised him" assumes they know.

### D-29 — The Field at New Orleans: **sound after the stated fix**

Holds: forts and a guarded obstruction "below the forts" are canon (L564); "mines under Logan" in 1870 are canon (L738), so Pacifican mine officers in a hut are covered; the armistice term on missions binds only "while the Union's armistice with Richmond holds" (L638), and Grant breaks it in July 1870. Shore-fired electric mines with cables are in period (they were used on the James in the 1860s). A night boat attack on the firing station rhymes with canon's 1862 ("his gunboats come up to break it and find it guarded", L564) and fits "Union attacks fail at New Orleans in autumn 1870" (L740). CR-092 A1 is met: his own conduct under fire before living witnesses; the Field "is not restricted to Company enlistment", and its third channel already counts Elias's Santa Fe captivity, which was in no Pacifican service, so a deed in Texan service counts. A corporal of nineteen among volunteers is unremarkable. A separate paragraph is mechanically right, because L740 opens unlabelled and a PROPOSED insertion inside it would capture the sentences after it.

Needs fixing:
1. **His judgement changes nothing as written (B2).** "The captain took the company toward them" and "the lieutenant left with the picket" mean the twelve are already staying; then he "asked to keep the twelve at the hut". The picket would have been there without him. The lieutenant must be about to follow.
2. "The field was fired at daybreak when the gunboats came up" makes a corporal's picket the hinge of the battle and fixes a mechanism of the 1870 defence that canon leaves alone. A8's own wording ("The cables are whole at daybreak") is enough.
3. "They stayed on the bank because the corporal walked behind them" is the chronicler's verdict; report the two facts and let them stand together. "In Pacifica's reckoning that night is his Field" is a verdict too, and it uses "Field" three hundred lines before L1037 defines it.
4. The Union comes from the Gulf, below. A feint "a mile upstream" of a hut that is itself below the forts has the lit boats row past the hut first. "Downstream" is safer. "Levee" below the forts cannot be checked here; "bank" is safe.
5. Tense: the storyline narrates in the present, and its next paragraph (L743) goes back to 1869–70 in the present. The past perfect reads as an afterthought.

Replacement paragraph:
> At New Orleans in the autumn of 1870 Silas Pruett is a corporal in the Texan company that guards the firing hut of one of Logan's mine fields, on the bank below the forts. On the night of the assault boats come at the bank a mile downstream with lanterns and shouting, and the captain takes the company toward them, leaving a lieutenant to bring on the picket of twelve. Silas has watched the boats for a quarter of an hour. He tells the lieutenant that men who mean to land do not light themselves, and the lieutenant keeps the twelve at the hut. Within the hour two boats with muffled oars come for the cables, and the lieutenant is hit in the first minute. The twelve are boys from three Texas counties. The corporal walks behind them saying their names, and they hold the bank until the company comes back. The cables are whole at daybreak. The two Pacifican officers in the hut write down what they saw, and their report is in the file when the Auxiliary commissions a Texan of twenty. Pacificans later count that night as his Field.

### D-30 — Jolo and the return: **sound after the stated fix**

Holds: Pacheco is Governor-General (L802), so "the Governor-General's commissioner" is consistent; parleys in 1877 before compacts in 1878 are in order; "has no Tausug" respects "Their Tausug text is authoritative"; captain at twenty-five, five years after his commission, is acceptable in a new force, and A8 leaves the ranks OPEN. The episode is the best of the six: it shows what he sees, he acts, and the interpreters confirm him only a month later, which keeps the gift narrow.

Needs fixing:
1. **The insertion breaks a pronoun (S2).** After it, L802 reads "The separate compacts are made with those houses first. **[APPROVED — CR-029]** Their Tausug text is authoritative, and the Sultan alone can consent to undo them." "Their" was the Sultan's compact and the datus' together; now it reads as the datus' compacts, or the houses. The trailing label is mechanically correct; the sentence under it has changed meaning. Insert before the 1878 sentence instead, which is also the order of time. Replace "so Pacifica inherits a Spanish garrison and a war." with:
> so Pacifica inherits a Spanish garrison and a war. <!-- CR-105: Jolo --> **[PROPOSED — CR-105]** A battalion of the Atlantic Auxiliary relieves the Spanish garrison at Jolo, and Captain Silas Pruett is among its officers. He commands the escort at the parleys of 1877 and has no Tausug. After the second parley he tells the Governor-General's commissioner which three men in the room the others look at before they answer, and none of the three is the man who speaks for the Sultan; the commissioner's interpreters reach the same three names a month later. **[APPROVED — CR-029]**

   This drops "The separate compacts are made with those houses first": canon's next sentence already has the "separate compacts with the datus who hold the real power", and "first" adds an order of signing nobody needs. It also drops "in 1876" for the relief: the Cortes votes the sale in 1876 (L800) and canon dates no handover.
2. **An undeclared premise (S4).** The storyline never places the Auxiliary in the Philippines, and the bible holds Armistead's "post-1876 Philippine service" as material "not a settled itinerary". D-30 settles that an Auxiliary battalion holds Jolo in 1876–79. It is a reasonable use of that material, but `## Canon tensions` says "otherwise none"; list it, and add `CT-ARMISTEAD` to the impact notes.
3. **"The Auxiliary's depot at Sacramento" in 1879 (S6)** runs ahead of L903 ("From 1882 to 1885 the Auxiliary's veteran battalions pass to the interior garrisons"). **"Her father's old mission"** asserts that a mission whose pastor died in 1850 (L292) and whose daughter left in 1851 still stands in 1879; canon has only "the mission school Silas's mother endowed" (L1281) in the 1880s. Abigail's move itself is needed and conflicts with nothing: she refuses California in 1863 (L568) and is at her son's side by October 1887 (L993). Replacement:
> In 1879 his battalion is brought back from Jolo to California and he is posted to Sacramento, and his mother leaves San Antonio for the town where her father had his mission.
4. **"That year" (S5).** The APPROVED sentence that follows ("a winter's night at Virginia City that year, on leave") takes its year from this PROPOSED sentence. Write "in the winter of 1879" there, so the proposal can fall away as `## B` promises.

### D-31 — The Sierra line: **the slide is sound after a small fix; the deputation is not sound as written**

**The slide.** Silas is on the Sierra line in January 1884 (L903, 1882–85); garrisons in the interior are canon from 1882; a snowshed stands at Donner in October 1887 (L993). That sheds and a working line exist by January 1884 is likely and unverifiable here. "Forty" and "thirty-one" are declared story assumptions in the CR's header, which is where they belong; the storyline uses MODEL for workbook figures, not for invented counts. Two sentences sit acceptably in the Militia Act paragraph, in order before June 1884, and the label after them is right. Fix "he takes forty men of the garrison into the shed, sending each in by name": he cannot both take and send, and A8 says he sends. The names are the New Orleans beat again (S8). Replacement:
> In January 1884 a slide buries a section gang and a relief train in the Donner snowsheds. With the slope above still moving he picks forty men of the garrison and goes into the shed with the first of them, and they bring out thirty-one of the buried alive.

**The deputation (B3).** Canon has "men of the old army, and Prosperity men" offer Sherman "the state after the founder". CR-071 E9.1 gives the logic: they "want a soldier to hold the state after the founder", and "with the one respected soldier refusing, the old army is left with Silas". They are passing Silas over. They would not ask the passed-over claimant, capped two years earlier by Sherman's own board, to lead the offer; and by this CR's own account he wants the state himself, so his declining is interest, not insight. "Is right nearly to the words" asserts a feat without showing what he saw, and it leans on the reader's knowing the historical Sherman's formula. It is also the Truce beat a second time (he stays out and is proved right). Replacement, which keeps him out of it, gives his reason, and puts CR-071's consequence on the page:
> They do not ask Silas. Two of his officers bring him word of it on the Sierra line before they go down, and he tells them Sherman will send them home: a man who made a board so that rank could not be given will not take a state as a gift. After that summer the old army has no one else.

If the author wants him asked, the offer needs a reason on the page (his name as cover for theirs) and the refusal needs to cost him something.

### D-32 — The Bread March: **sound after the stated fix**

Holds: the border is the inland command's in 1894 (L1029 "his border command"; CR-016 "warden of the border with the Union"). "A few score among hundreds" agrees with L1113 ("Pacifica detains hundreds and tries the armed men") and with CR-015 ("detains the marchers by the hundreds and tries the armed men"): the armed are a part. "The court later finds him wrong about a handful" presupposes acquittals and fixes no sentence, so the OPEN stands; it is also the one place in the six episodes where he is fallible, and should stay.

Needs fixing (S3):
1. **Place.** At L1029 the reader has not yet been told of a post or a camp ("A border post is attacked and men die" is L1113, eighty lines on), and the paragraph is about 1887–89. The detail belongs at L1113.
2. **Sequence.** L1029 says the marchers are detained, fed and tried; the insertion then goes back to an undetained camp. If "the camp" is where they are held, nobody wants it fired on; if it is the marchers' own, the text does not say how armed men are taken out of it one at a time without a fight.

Leave L1029 as canon has it. At L1113 replace "Pacifica detains hundreds and tries the armed men fairly, on film." with:
> Pacifica detains hundreds and tries the armed men fairly, on film. <!-- CR-105: the camp --> **[PROPOSED — CR-105]** The dead at the post are Silas's men, and the marchers who got over the pass are camped below it, ringed by his command; his officers want the camp fired on. He rides round it with two sergeants before he gives any order and puts the armed men at a few score among hundreds who came for bread. He has kitchens set up at the wire, and over two days his sergeants take those men as they come up to be fed. The court later finds him wrong about a handful.

The existing **[APPROVED — CR-039]** label follows. The kitchens give canon's "fed … not shot" a use; if the author dislikes the invention, any stated means will do, but one is needed.

### D-33 — Three small additions: **sound, with wording fixes**

- **The notice stops.** In character, and the PROPOSED sentence falls away cleanly. The Truce is signed in spring 1887 (L989), after that January's notice, so "stops in 1887" is a year loose. Write: "After the Truce gives him his command for life she lays no more."
- **The table, L1035.** "The inland commander's wife" is right for 1888 and 1896: the command is his from the Truce (L991) until 1912. Each of the 124 counties has a Commissioner from 1888 (L975, L1035), and the old capitol is the command's headquarters (L977), so a Commissioner at Sacramento and a dinner there fit. Where it is put, it cuts "Ordinary people notice less: …" off from its Oregon example. Put it after "and Victoria recalls him early in 1889.", as a third Commissioner, with **[APPROVED — CR-071]** restored before "Ordinary people notice less".
- **The coxswain, L1374.** A ship's boy of twelve to fifteen in 1879 is forty-two to forty-five in 1909, a credible senior petty officer. But Kiyoshi's own ships are Japanese-crewed (bible: "the Keelung squadron's Japanese-crewed ships"; his flag is in *Izumo*), so the man must be marked as a Pacifican of the common fleet (L1321: "the command of the common fleet"); and a coxswain belongs with a boat, not at a railway station. Sacramento is a river port. Replacement: "At the landing Silas greets the coxswain of the Count's launch by name, a Pacifican petty officer of the common fleet: he last saw him as a ship's boy on the transport from Jolo, thirty years before." This sentence depends on D-30.

## Blockers

- **B1 (D-28, L568).** Caleb answers as an eyewitness. Canon: L523 "finds him and keeps his watch"; CR-061 "Caleb finds Pruett among the dead". Fix: the L568 wording under D-28.
- **B2 (D-29, new paragraph after L740).** The picket is already staying when Silas asks to keep it, so the judgement the Field rests on changes nothing. Fix: the lieutenant is left "to bring on the picket" and keeps it at Silas's word (paragraph under D-29).
- **B3 (D-31, L903).** "Silas has been asked to lead the deputation" conflicts with CR-071 E9.1 ("the old army is left with Silas" only after Sherman refuses), and "is right nearly to the words" is asserted. Fix: the wording under D-31.

## Should fix

- **S1 (D-28, L523/L568).** "Shot before he had spoken" implies a volley fired at a man riding to talk; canon's trigger is "when the Texan wagons come up to the mill". Fix: wording under D-28.
- **S2 (D-30, L802).** "Their Tausug text is authoritative" loses its antecedent after the insertion. Fix: insert before "In 1878 a compact…".
- **S3 (D-32, L1029).** "The border post" and "the camp" appear before L1113 introduces them, and after the detention they precede. Fix: move to L1113 with the sequence and the means stated.
- **S4 (Canon tensions).** "Otherwise none" is not accurate for revision 6. New premises to list: an Auxiliary battalion at Jolo in 1876–79 (bible, CT-ARMISTEAD: "not a settled itinerary"); Abigail's move to Sacramento in 1879 (L568 "She will not come to California"); a railway with snowsheds and a garrison at Donner by January 1884; a shore-fired mine field at New Orleans in 1870. None conflicts with canon; each is a premise the author should see named.
- **S5 (card paragraph after L903).** "Virginia City that year" (APPROVED) depends on the PROPOSED 1879 sentence. Fix: "in the winter of 1879".
- **S6 (D-30, card paragraph).** "The Auxiliary's depot at Sacramento" in 1879 against L903 ("From 1882 to 1885 … pass to the interior garrisons"); "her father's old mission" presumes a survival canon does not give. Fix: wording under D-30.
- **S7 (L903 and the card paragraph).** "His other gift is the one his father had before power" comes first, with no gift before it; "Silas has a gift his father never had" opens the next paragraph. They were written for the other order. Fix: L903 "He has the gift his father had before power: frightened men stand when he is with them, and he does not forget a name."; card paragraph "He has another, which his father never had."
- **S8 (the same beat twice).** Men held by their names: New Orleans, the L903 statement, the Donner slide, the roll read "the dead first and by name" (L1039), the coxswain. New Orleans and the slide are one beat told twice. Keep the names at New Orleans, the roll and the coxswain; let the slide show him going in (wording under D-31). Staying out and being proved right is likewise told at the Truce (L991) and at the deputation; B3's fix reduces it.
- **S9 (D-33, L1374).** The coxswain at "the station", in the suite of a Japanese count. Fix: wording under D-33.

## Minor

- **M1 (L740).** "A mile upstream" of a hut below the forts; "levee" unverifiable. Use "downstream" and "bank".
- **M2 (L740).** The mine-field paragraph over-credits him if the field "was fired at daybreak when the gunboats came up". End on the cables.
- **M3 (L740).** "In Pacifica's reckoning that night is his Field" precedes the definition at L1037. "Pacificans later count that night as his Field."
- **M4 (L802).** "That relieved" is past tense in a present-tense record; "in 1876" dates a handover canon does not date.
- **M5 (L903).** "The deputation" has no antecedent; canon says only that men "offer Sherman the state". Removed by B3's wording.
- **M6 (L903, Lydia).** "She stops in 1887" is a year loose (see D-33).
- **M7 (L1035).** The insertion splits "Ordinary people notice less" from its Oregon example (see D-33).
- **M8 (L523).** A dead man's reasoning is narrated ("because he does not think…"). Give the ground, not the thought (see D-28).
- **M9 (A4b).** The CR says only the fold and "two plain statements of his practice" remain. By my count three plainly figurative uses remain (see the literary check); correct the note or cut one.
- **M10 (impact notes, C).** Add: `CT-PASTOR-DAUGHTER` moves to Sacramento in 1879 (if D-30); `CT-ARMISTEAD` (the Auxiliary at Jolo); `CT-LOGAN-TURNER` (his field is where Silas wins the Field, if the wording above is taken); the bible's "when the half-brothers meet for the only time" (CT-SILAS-CLAIMANT) to match "meet as brothers for the only time".
- **M11 (card paragraph).** The sentence on his mother's move interrupts the card player. It would sit better opening the Lydia paragraph ("In 1879 … In 1881 he marries…"). The same paragraph has him in "Sacramento's Chinese quarter" before the sentence that brings him to Sacramento.
- **M12 (L1029).** "The court later finds him wrong about a handful" leans on the OPEN at L1113 ("The sentences and any detention settlement remain to be specified"). It fixes no sentence; say so in `## Canon tensions`.

## Literary check

**Figurative card-game uses left in the `## B` insertions** (card rooms, tables, faro, markers and the book are literal and not counted):
1. L901: "It is a game with no one across the table." (the examination)
2. L1308: "The crown is a hand he cannot win, and he folds it." (the author's fold)
3. L1374: "He had gone to Thalassia to pay the one debt he owed." (the confession as a debt)

Borderline, three more: L903 "the country his father took at hazard"; L1029 "To hold a paper and call nothing is his own practice with a debtor of standing", literal about him and placed so that the Regent's hold on the Donner report becomes a marker; L1308/L1374 "as he watches every man who sits across from him" and "had not read her". Down from the fourteen the CR reports for revision 5, and none is in the new episodes. The direction has been followed.

**Does each moment show him perceiving and acting?**
- 1863, the question: shown. It is a question, not a verdict.
- 1870, New Orleans: perception shown (the lit boats); the act changes nothing until B2 is fixed.
- 1877, Jolo: shown, acted on, modestly confirmed. The strongest.
- June 1884, Sherman: asserted. Nothing he sees is on the page (B3).
- Winter 1886–87, the Truce: narrated knowledge ("He knows it, and he knows that…"); the act is silence. Approved under D-21; it works because Donner then shows the silence was the stronger position.
- 1894, the camp: perception shown (he rides round and counts) and fallible; the act lacks a means (S3).
- 1906: shown ("sees a woman who means each thing she says") and acted on (he asks for nothing more).
- 1912: asserted ("had not read her"), but it is a conclusion the reader has watched arrive.

**Sentences that state a theme, pass a verdict or sound like an epigram.** New in revision 6: "they stayed on the bank because the corporal walked behind them saying their names"; "In Pacifica's reckoning that night is his Field"; "is right nearly to the words"; "because he does not think that men who came to the valley to buy flour will fire on him". Carried from approved text, for the author's eye only: "It is a game with no one across the table"; "His other gift is the one his father had before power"; "To hold a paper and call nothing is his own practice…"; "the one forgiveness he has left to give"; "what it will do and what it will not". A recurring mannerism is "one" used for weight: "asks one question", "The one game the card rooms still tell of", "the one debt he owed", "the one forgiveness", "his one quarrel", "one more thing begun", beside canon's "Julian asks her one thing" (L1733). "Neither brother says more" (L1374) repeats canon's "Neither says more" (L1733). Thin them at integration.

**A paragon?** Not yet, but revision 6 leans that way. Its six new episodes are five successes and one success with a blemish, and they add nerve under fire, diplomacy, a rescue, political foresight and humane command to the card table. They hold together because all but one are the same narrow gift (he reads men, and men stand for him); the exception is the Sherman prediction, a statesman's foresight, and it is the one to lose (B3). After the fixes he has one Field deed, one observation the interpreters would have reached anyway, one rescue, and one camp where he is wrong about a handful. That is narrow enough.

**Beside canon's failure.** The episodes make the capping harder to bear: a man with a witnessed Field deed, Jolo and the slide behind him fails a paper marked by number, which is what L901's "grievance … has his face" needs. They do not soften the decline, since the last success is 1894 and canon's drink, nativists and shame come in 1906. The one strain is 1894 against 1906: the man who would not fire on foreign marchers lends his name to a board that segregates children. Canon's "privately ashamed" carries it; add nothing.

**Length and order.** L903 grows by two paragraphs and stays readable. The card paragraph runs from his youth at Galveston to about 1885 inside a section that has just reached 1891, an approved placement (D-27), with the small disorder of M11. L1029 becomes a Silas paragraph inside a paragraph about Victoria's bargaining and jumps to 1894 (S3). L1374's 1909 passage is long and holds because each sentence is an act.

## Holds up

- **Knowledge.** Silas does not learn before autumn 1912 that Victoria holds the report: L993's "through his report the Regent knows" and L1029's sentence are the narrator's, and L1308 keeps "Silas does not know she knows". Lydia never learns of the shot (L993 "She knows nothing of the shot"; nothing later undoes it). Tate signs nothing and "never speaks of it". Julian's question of 1928 (L1733) still works with Tate in the hut: it asks whether Tate knows the Regent knows.
- **Dates and ages.** Silas nineteen in 1870 (canon), twenty at his commission, twenty-five at Jolo, thirty-two at the slide, forty-two in 1894. Lydia born about 1859: twelve in 1871, married at twenty-two, thirty-seven in 1896. Tate twenty-one in October 1887 and sixty-six in 1932. Twenty years in the Regency Council (1887–1907). The coxswain's thirty years (1879–1909).
- **Titles.** "The inland commander's wife" in 1888 and 1896; "Captain Henry Pruett" as commissary; "the Governor-General's commissioner".
- **Protected intent.** Untouched: no culprit for Noe, nothing on Julian's style, the Hawaiian throne or extermination. The Bread March episode sits on the right side of the last.
- **Anachronisms.** None found: deal seconds, faro, fan-tan, pai gow, a japanned box, muffled oars, a requisition, cabled mines.
- The **"meet as brothers"** amendment at L1374 is right (L975: both sit in the Regency Council from 1887), and the ledger carries no quote on it.

## To integrate

1. Author's word on D-28 to D-33 with the fixes above; then update the decision table and the labels in `## B`.
2. Rewrite `## B`: L523 and L568 (B1, S1, M8); the paragraph after L740 (B2, M1–M3); L802 moved before "In 1878" (S2, M4); L903's three blocks (B3, S7, the slide); the card paragraph (S5, S6, M11); the Lydia paragraph's last sentence (M6); L1029 restored to canon plus the approved "paper held" sentence, with the camp moved to a new L1113 block (S3); L1035 re-placed (M7); L1374's coxswain (S9).
3. Correct `## Canon tensions` (S4, M12), A4b's count (M9), A8/A9 to match the new wording, and the impact notes (M10).
4. Re-run `preflight.py --draft` and re-simulate; check again that every `Replace:` string is unique. The moved L802 and L1113 blocks have new anchors.
5. Add `CT-LYDIA-MERCER` to `character_registry.json` in the same commit as the fact change; update the bible, registry notes, `AGENTS.md` and `change_requests.json` as C lists.
6. Integrate; then `sync_master_storyline.py --write` and `--check`, `ledger.py check`, `preflight.py --integration`.
