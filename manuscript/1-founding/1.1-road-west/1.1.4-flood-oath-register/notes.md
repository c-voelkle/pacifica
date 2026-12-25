# 1.1.4 The Flood, the Oath, and the Water: notes

## Resume here

- G1 passed 19 December, G2 passed 19 December, Stage 3 decisions R1–R7 approved 19 December.
- Chapter 19 (The Flood) passed G3 on 20 December at r8.
- Chapter 20 (The Paper) is at r4 (Pass A, Pass B, an outside review and the author's edits) and is with the author: https://claude.ai/artifact/9TbUgGEeLyg9mKnQQnUxSM.
- Chapter 21 (Sonora) stands at r7 with the author's OK (20 December, 08:34; the print moved at 08:38 and made background at 08:40): https://claude.ai/artifact/Mcz1w1peJirRog4dewiRCJ.
- Chapter 22 (The Mission House) passed G3 at r4 (20 December, 11:06): https://claude.ai/artifact/7kAHoTh8LUYzsh4BfW6KrQ.
- Chapter 23 (The Letter) passed G3 at r5 (20 December, 12:26): https://claude.ai/artifact/7JjLxm1aYQqPcwNkaxUw3D.
- Chapter 24 (The Oath) passed G3 at r6 (21 December, 08:29: "I'd say we're ready for stage 5"): https://claude.ai/artifact/2nh3jQkadaRjTgNtDid7Y7
- Stage 5 (checks and review) is under way; G4 follows. The latest entry at the foot of this file is the detailed resume point.

## 19 December 2026, the brief

- Built from the author's skeleton of 18 December (`section.toml`, `plan`: five chapters, ~12,500–13,500 words, Sonora a Caleb chapter, the 1851–52 consolidation moved to 1.1.5), canon L341–L386 after CR-108-R7, and 1.1.3's handover (lock log).
- **Found in canon while briefing:**
  - L350 puts the stove and the knoll's bet on the same night (Q3).
  - Quiroz's paper is his, not Elias's: canon does not say how it reaches the committee's table (Q5).
  - Manjirō (L433) and Hikozō (L435) fall inside the span, and neither is in the skeleton (Q10).
  - Canon gives no month for the election of 1850 (Q9) and no route for the invitation to Honolulu (Q13).
  - CR-109's earlier text differs from the storyline in three places (the list or the kitchen, the washtub or the roofs, the charge's season); the storyline governs (brief §3).
- The section's amendment will be `CR-108-R8` (1.1.3 lock log).

## 19 December 2026, 08:43, an outside review of the brief

The author forwarded a review of the first draft. Adopted into the brief and the G1 doc (rev 19):
- Abigail was off the page for chapters 20 and 21 together, about 4,800 words, and had about a quarter of the section. The two hearings are now one committee scene (~1,300) and a Sunday at the mission follows it (~450); Sonora is two scenes (the recorder's table carried inside the meeting); the winter is two scenes, the thread and the letter, with the treaty between them. Abigail now has about 4,500 words of 13,100, and no chapter is without her except Sonora. (Q1, Q5–Q7, Q12)
- A note on Abigail's voice in §6, with Dame Shirley as the period ear.
- Lot's letter is an invitation only; Perrin's demands are left for Honolulu (1.1.5), so the sailing is not read as duty (Q13).
- Manjirō lean, about 450 words, opening chapter 22 (Q10).
- The wharf: Caleb waits for one word to carry to her and gets an instruction about the assay accounts (Q16).
- "Hat in hand" is on `tics.toml` (author, 17 December), so the court keeps the font's echo by another gesture unless the author waives it (Q15).

Not adopted: the review's 12,000-word target, below the skeleton's 12,500–13,500; and its modern fictional models for Abigail (Mattie Ross, Jo March), in favor of a period ear.

## 19 December 2026, 10:01–10:45, Abigail's voice

- **Asked:** the author rejected Dame Shirley as a model (a letter shows how someone writes, not how she talks) and supplied four public-domain novels: *Tom Sawyer*, *Huckleberry Finn*, Eggleston's *The Circuit Rider* (Randel's 1966 edition, of which only Eggleston's text, pp. 25–253, is used) and Kirkland's *A New Home—Who'll Follow?* (a scan, read by OCR). He asked for one voice in two registers: playful dialogue in 1.1.4 and the grave first person of I-2, recognizably the same woman.
- **Built:** `manuscript/style/voices/abigail.md`, the voice sheet: canon's lines, what each book gives with page references, seven constants, the dialogue register with sample lines, the I-2 register with a register test, her words, and the calibration. Also `abigail.toml`, the measured targets for I-2, read by `voice_check.py`. Both are PROPOSED.
- **The hinge:** Aunt Polly mourning Tom (*Tom Sawyer*, ch. 15) uses the same tools as Aunt Polly scolding him (the thimble, the Pain-killer, a line said twice). Mrs. Danforth tells two deaths and then steps back into the day's work ("Well, all this is neither here nor there").
- **Calibration:** the first version of the register test missed its own bands (a 50-word sentence, a "which", "and" at 73 per 1,000). The passage was fixed, and the mean-sentence and "and" bands were set more honestly (14–20; 40–65).
- Brief §6 now points to the sheet.

## 19 December 2026, 10:21, an outside review of Abigail's voice

The author forwarded a review of the voice sheet. All four points were adopted (sheet, profile, voice doc rev 10, brief §6):
- **Aunt Polly age drift.** Her dialogue is a peer's, not an aunt's. Canon's motherly note sounds at most once a scene and mostly early. From the thread to the walk home she leans on Mary Jane Wilks and Patty Lumsden. "Go 'long", "laws" and "land's sake" are dropped as aging markers. The trap question now works on his pride ("Both ends?"), not his dinner.
- **Two modern beats** rewritten: "Coffee isn't a what" is cut; the walk home's parallel "I want …" clauses are now plain and in pieces.
- **The "and" band**, which had been widened to 40–65 to fit the test passage, is tightened to 38–52, centered on Polly and Danforth. The passage was trimmed inside its long sentences (splitting them dropped the mean to 12.6) and now reads 47.6. "But" has no floor.
- **The verdict tied to her flaw:** the short verdict is also how she trims a truth she will not reopen ("That was true enough."), never pointed out in her own voice. This ties I-2 to the Chronicler's reading of her papers (`deathbed`, `three-fires`).

## 19 December 2026, 10:35, a second review of Abigail's voice

The author forwarded a second review. Both points were adopted:
- **Her eye.** Every other point of view has a stated lens. Hers is what people carry, finish and leave half-done, and their clothes as a mender reads them, set against what they say: she grew up hearing men give their experience at class meeting on Sunday and watching who chopped the wood on Monday. It is how she trusts, not a sneer. It explains the rail and the gazette, the sailing taken as his answer, and Pruett. It is now in §3 of the sheet and in `abigail.toml`'s profile.
- **Scripture on the page.** A bent verse in her dialogue ("The laborer is worthy of his hire. You'll get pie, which is more than that rail is worth."), the eye in a sample ("Who sews your buttons? That's a landlady's stitch, and she doesn't like you."), and a second I-2 test: Charles Wesley's *Jesus, lover of my soul* (1740) at the washtub, stopped at "while the nearer waters roll". The two I-2 passages measure together inside every band (244 words; and 49.2).

## 19 December 2026, 10:43, Abigail as Elias sees her

The author: most of her scenes are in Elias's point of view, so decide what she looks like, what he sees in her, what he notices (the good, the neutral) and one or two small things that make him pull away. The pull should come mostly from outside (the sea, distant lands and peoples), with perhaps a perceived flaw at one or two moments. Proposed in brief §4 (*Abigail, as Elias sees her*) and asked in Q19, building on the locked lines of `eli` and the author's note of 18 December (beautiful, never drawn as old):
- **Looks.** Tall for a woman; straight dark brows, high cheekbones, a long jaw and a wide mouth, grave at rest; dark brown hair, middle part, knot at the nape; gray eyes (the free choice); hands older than her face; brown to the sleeves; no ornament, by the Methodist rule.
- **What he sees.** With her he feels a thing before he reckons it. Her kitchen is the one working thing he didn't build; she asks nothing of the Director; she knew the boy; he is never right at her table.
- **The pulls from outside.** The boats' hours (Stage 3 finds the boat), Manjirō, Lot's letter, and the sea he fears.
- **The perceived flaw: she finishes things.** It shows twice: the coat on Manjirō's evening, and the trim in the letter scene ("Mr. Thorne, come for her father's books"). The trim rhymes with I-2's boarder's shirt. Neither moment is a quarrel or the reason he sails, and nothing excuses him.
- He has left her once before, at fourteen in April 1838. It is never stated in 1.1.4 and is left to I-2's brief.
- **10:58, the author:** her eyes are cornflower blue (brief §4, Q19).

## 19 December 2026, 11:23, a second outside review of the brief

The author forwarded five points. All were adopted (brief header, 11:30):
1. Pruett was off the page for ten months before I-2. He now stands at Merritt's grave and fills it (Q11).
2. The trim moves from the letter to the thread, so the letter stays warm until Lot's envelope. "Come for her father's books" is now literally true six weeks after the funeral, which makes it a trimmed truth and not a lie, and it rhymes with the boarder's shirt.
3. The leave goes to 1,050 words and opens late in the reading, at "never in spirits" (Q14).
4. "The sea is what he fears most" is cut. His fear is the ford, which is worked through in 1.1.5 (Q4).
5. C1 goes to 350 words, the short form's limit (§8, Q8). §6 is synced with the voice sheet's lens and Scripture.

Found on the way: Methodists of her day did not dance. In Eggleston, the preachers "made war on dancing and jewelry", and L379 has her with the mission's women who keep the tables. On the levee she keeps the table. The voice sheet's levee line is now "Elbows in, Eli. A lady doesn't steer." / "I don't dance. I keep the table." The alternative, one dance against the rule, is in Q19.

The plan is now about 13,300 words, with chapter 21 at 2,050 and chapter 22 at 4,000.

## 19 December 2026, 11:55, a third outside review of the brief

The author forwarded four points:
- **Adopted.** The trim moves to the end of the thread, weeks after the turn. Two months after the funeral, the father's books are still to be given away.
- **Adopted.** Caleb sees them once, at the mission gate in the letter scene ("That's a soldier's stitch. You did that yourself." / "Yes, ma'am."). It plants why she tells Caleb first in I-2.
- **Adopted.** §1 now says the levee, not "the dance". What takes him is put as horizon, not duty, with the author's two-claims stance (10 December) kept.
- **Not adopted.** Splitting chapter 22. The skeleton fixes five chapters, and the locked chapters 1–18 run 1,900–5,200 words (about 3,600 on average). The split is offered as Q1's alternative.

The plan is now about 13,400 words, with chapter 22 at 4,080. The levee recommendation (she keeps the table) is unchanged and backed by the review. It is still the author's decision.

## 19 December 2026, 12:22, G1

The author decided G1 (brief §10):
- **Recommendations accepted:** all of Q1–Q19 except Q6 and Q8.
- **Six chapters** (reader chapters 19–24). Chapter 22 ends on the trim and chapter 23 on Lot's envelope.
- **Q6:** the agent is not the source. "Priority of April" is in the public district book.
- **Q8:** C1 keeps three pieces. Monterey and the coin go to 1.1.5, recorded in 1.1.5's notes.
- **C1–C3:** new *why/how* questions.
- **C3:** names groups, not Broderick.

**Resume here (superseded 13:50):** Stage 2 (scene records) on the six-chapter plan.

## 19 December 2026, 12:35, naming pins before Stage 2

The author asked for five naming pins in §7. Each was checked:
- **Manjirō:** "John Mung" from the whaler's crew; the surname Nakahama came only later, with samurai status. Searched 19 December; NDL portrait database, Wikipedia.
- **Pruett:** "Brother Pruett" in Abigail's mouth, kept from the voice sheet rather than "Mr. Pruett". Eggleston's Sister Sharp says "Brother Goodwin". Caleb says "Pruett", as in 1.1.1 and 1.1.3.
- **Merritt:** "Brother Merritt" in the congregation's mouths.
- **Caleb and Abigail:** "Mr. Vance" from her; "ma'am" and "Miss Merritt" from him.
- **"Accession":** locked prose uses it only for the archive's 1931 accession, and 1.1.2 says "annexation". So the faction's name is glossed once in chapter 20.
- **The three papers:** landing paper, first paper and oath, as 1.1.3 uses them.
- **Places and terms:** checkers; Front Street, Second Street and the embarcadero; the bank in January 1850, the levee once built.

## 19 December 2026, 12:41–13:50, Stage 2: stubs and the fresh-context review

**Stubs.** Six chapter files, 19–24, with 19 scenes and about 13,380 words in targets. Each record carries build, unsaid and weight, and each chapter its mode. `section.toml` now has its synopsis, turn and chapters.

**Chronicler.** `chronicler.toml` holds the cards for C1–C3, with the author's G1 questions. All three are filed short-form, including C3. The finding aid gains fourteen papers and the silence `the-riders-1851`.

**Threads.**
- Paid off: quiroz-paper, sealed-registry, merritts-wish, sewn-plutarch, tumu-condition, spirits-article, lycurgus-oath. renegade-dragoon is paid again at Sonora.
- Planted: occupancy-instalments, charge-afterlife, manjiros-passage, mounted-police, american-river-farm.

**Checks.**
- `outline.py check` is OK. Its three warnings are the court, the levee and the walk home falling on 31 May, which is intended.
- `chronicler.py cards` is clean; catalog: 94 of 94 cites name a paper.
- Research: our world's Sacramento had three newspapers by May 1851 (the Daily Union from 19 March; the Transcript merged with the Placer Times in June). Canon has two, so this is a G2 decision.

**Fresh-context review.** A separate reviewer worked from the files only and found 13 MUST items. All are applied:
- the flood's bet is on each man's roof (L350), and on the levee he tells the men from the boats their roofs (L379);
- the committee now has what wins the vote (L353), the 1847 sheet, the three-part answer and the finding of no law broken (L356);
- the Occupancy Act is read correctly (L363);
- C1 gets sources for the sounding, his reason and Vallejo's knowledge;
- C3 carries the word in the camps (L379) and its job is settled;
- the cites map to the right papers;
- two builds no longer enter on a state already under way;
- the Mines office's gazette is replaced by the town's papers at Sunday;
- the court stops on the fiddlers;
- the letter's turn is the back way and the hour;
- the boat sounds twice.

Most SHOULD and COULD items are also applied: Sunday re-aimed, the thread's reveal, the chair, boots and checkers each in one scene, the interpreter's particular, the farm's object, the humming, Pruett at the levee, the gate, and Manjirō moved to September. The voice sheet's stove and thread lines are synced ("darning thread" is the locked word).

**G2 doc.** "Pacifica 1.1.4 · Stubs and record (G2)", https://claude.ai/artifact/AaQAcLcPKKsaTFhDPmW3Us. It sets out ten record decisions, each with a recommendation.

**Resume here:** G2. The author decides the ten record decisions and reads the stubs. Stage 3 (research) follows.

## 19 December 2026, 14:04, G2 passed (the author)

**The record sheet's ten decisions** (G2 doc, §3). Seven were accepted as recommended:
- 3: Pico writes to Andrés, to be read to the rancheros.
- 5: two Sacramento papers, unnamed in the prose.
- 6: the fire companies' claim is a company history of the 1870s, cited strictly for the retrospective claim.
- 7: the district recorders' circular of 1852.
- 8: where the papers are held.
- 9: the American member is unnamed; Vallejo's papers are undated, left for CR-112.
- 10: C3 stays short-form.

Three were tightened by the author:
- **1.** San Francisco; the title is *A Statement of Facts Relating to the Mines and Their Director, with Extracts from the Minutes*. "Extracts" is the period's phrase and signals the selection.
- **2.** The interim rent is set by the Act on the county surveyor's valuation, with no figure on the page; "the register" means only the land register of 1852.
- **4.** The leave line is written in by hand on the printed form: "No lease shall be granted across the tract without the nation's leave, given in council."

All are in the finding aid.

**A second stub review** was forwarded with the decisions. Applied:
- **The committee:** set in the Assembly chamber, with the House in committee of the whole (L353 and L356 in one session). The hostile member brings the district book's certified copy himself to attack the Director's impartiality on the bill; Quiroz's sheet turns that into the charge, and Elias comes ready.
- **The thread:** 1,000 words. The bitten thread carries the chill; "the small cold" is cut from both records.
- **Manjirō:** 550 words, with about 450 at the counter so the reader hears him.
- **The letter:** 1,000 words. The second boat whistle moves to Manjirō's evening, so Lot's envelope is the letter's one outside pull, and her eyes on his hand carry the gate.
- **The stove:** the note now explains why her father's chair appears only in her threat.
- **C1:** only the three papers in play take sentences.
- **Trims:** the boats go to 1,300 and the meeting to 1,200. The review's proposed trim of the committee was not taken: it carries the three-part answer added at the outline review.

The total is about 13,500 words: chapters of 2,400, 1,750, 1,950, 2,100, 2,300 and 3,000.

**Resume here (superseded 14:50):** Stage 3 (research). Open items:
- the flood's days and the knoll;
- the Assembly's sitting and committee-of-the-whole procedure;
- the Sonora meeting;
- Manjirō's 1850 and the *Eliza Warwick*;
- the 1850 cholera;
- the levee's date;
- the sailings of June 1851;
- the San Francisco boat and its hour;
- our world's Squatters' Riot, for the analogue.

## 19 December 2026, 14:12–14:50, Stage 3: research

The author swept two crumbs (chapter 20's mode_note; a stray "the coin" in the brief's §2) and gave the green light for Stage 3.

**`research.md`** holds:
- **§1, whereabouts:** Sutter, Castro, Manjirō, de la Guerra, Vallejo and Marcus are pinned in `whereabouts.toml`. Manjirō's scene is narrowed to 1–10 September 1850.
- **§2, particulars scene by scene,** from the author's library: Bancroft VI pp. 329, 451–454; Pitt, ch. 3; Taylor, *Eldorado*, ch. XXI. The web supplied the Baltimore Chapel markers, Manjirō's lives and the Sacramento papers.
- **§3, the Chronicler's readings** (layer 3) with the referee's checks. The finding aid's background papers now have their agendas.
- **§4, seven decisions, R1–R7:** the knoll; the dry Sunday of 6 January; the mission taking Owen's place, with the prefabricated chapel moved off its blocks; the Assembly in the frame house's front room; Merritt's death about 1 November in Sutter's cemetery; Saturday 31 May and the mission's women leaving at midnight for the Sabbath; the ship unnamed.

The decision sheet is the Claude Doc "Pacifica 1.1.4 · Stage 3 decisions", https://claude.ai/artifact/NJUa3UdAjFwipSaXjhg4dK.

**Resume here (superseded 15:05):** the author decides R1–R7. Then come the stubs' small updates (the fence's weather; the grave's date and place; the walk home's hour) and Stage 4 (drafting).

## 19 December 2026, 14:33–15:05, review of the Stage 3 decisions

The author forwarded a review. It accepts R1, R2 and R4–R7 and pushes back on R3: a mission house out on the fort road collides with "the steps up from the river" (`the-letter`), the levee as the back way (`research.md`), the masts over the roofs (brief §4) and the walk home from Front Street.

**R3 revised** (`research.md` §4):
- The house stands on the rise where the fort road leaves the town, about a mile back from the river, where the flood stopped (California State Archives lithograph note: "for a mile back from the river"). The knoll is farther along the same road.
- The masts stay; seen from the rise they are truer, not a collision.
- The walk home stays.
- The back way stays the brief's, and my note that made the levee the back way is withdrawn.
- The water comes from the waterman's cart at the gate. Sacramento bought river water by the gallon from carts until the water works opened in 1854 (HMdb marker; Wikipedia).
- The reviewer's Option B (a riverfront lot) is declined: Front Street was under water (Bancroft VI, p. 453).

**Sync notes adopted:**
- R4: "the gallery" is the public's bench behind the rail, not a balcony.
- R5: the sexton stays and Pruett takes the spade from him. My R5 text had wrongly said the boarders bury Merritt themselves. Canon's "the mission's plot" (L366) now lies in Sutter's cemetery.
- R6: the levee scene ends with the women beginning to fold the cloths.

The decision sheet is updated (§2 R3–R6; new §3 lists the five stub edits that go in on the author's word).

**Resume here:** the author approves R1–R7. Then apply the five stub edits of the sheet's §3 and begin Stage 4.

## 19 December 2026, 14:39, R1–R7 approved; Stage 4, chapter 19

The author: "I approve r1-r7. You can proceed to draft the first chapter." R1–R7 are recorded as decided in `research.md` §4, and the five stub edits from the sheet's §3 are applied to the-fence, the-committee, the-grave, the-letter, the-levee and the-walk-home. The brief's Q2 now reads "a cold, still day".

**Drafting packet additions** (PROCEDURE.md, Stage 4, item 1):
- **First appearances** (new to the reader):
  - *the mission*: Merritt's Methodist mission, come overland from Independence in September 1849.
  - *the mission house*: on the rise where the fort road leaves the town.
  - *the chapel*: down in the town, on a lot Sutter gave; a house made in Baltimore and shipped round the Horn (R3).
  - *the knoll*: farther up the same road, above the water; the boats land people there, and a list goes up there.
  - *the City Hotel*: on Front Street; its second storey reached from boats.
  - *the hospital*: its attendants gone in the night.
  - *Ybarra*: a Chilean steersman from the yard (invented; one section).
  - Walk-ons: the rivermen, a whaleboat's crew who hire by the hour; the fiddler; a grant-holders' agent and a squatter whose names sit on opposite sides of one petition; a Sonoran family; the man in the buffalo robe.
- **Reminders** for people the reader already knows:
  - *Merritt*: the nose with its ridge and turn to the left (1.1.1).
  - *Pruett*: the saddler out of San Antonio, Caleb's messmate on the Jornada and at Tlatelolco, the grace over the pot (1.1.1). The bridge comes from canon: by the Gila road in spring 1849 on Caleb's letter, with two wagons; freights to the southern camps; boards at the mission; means to go home to his mother.
  - *Sutter*: known from 1.1.2 and 1.1.3; one beat.
  - *The yard at Carquinez*: known from chapter 18.
- **Entry bridges:**
  - *the-fence*: since the street in December he comes up most Sundays for his dinner. He is no Methodist (baptized at Monterey), so he comes up while they are at the chapel, finds the rail down from the storm before Christmas, and she comes up ahead of the others to see to the dinner.
  - *the-boats*: the storm came on Tuesday the 8th and he sent down to the yard by the down boat; he has been in a hulk's skiff since the river came over on Wednesday afternoon; the yard's boats came up behind the steamer in the small hours of Thursday the 10th.
  - *the-stove*: Friday night, the third, at the water's edge below the rise, where the boats come in.
- **Particulars** (`research.md` §2): the dry Sunday and the standing water with a ferry; the City Hotel's upper windows; boats for hire by the hour (the scene's one figure, in a riverman's mouth); the abandoned hospital; the masts; "a knoll or ridge"; the fort two miles back. Left on the shelf: the four feet, the four-fifths, the steamer in the streets, the drowned animals beyond one mule, the gold in the streets afterward.

### Chapter 19, r1 → r2: Pass A and Pass B (19 December 2026, 14:53–15:20)

Two reviewers, each in a fresh context:
- **Pass A** (canon and craft) had the chapter with its records, canon L345–L366, brief excerpts, research §2 and R1–R7, the locked text it continues, and the rules and voices.
- **Pass B** (blind reader) had `tools/blind_packet.py 19` only.

Neither found a canon break or a leak of the three unsaid lines. All three scene openers pass. **One fix list, applied in r2:**
- **Pronouns.** Pruett, not "he", answers at the boat. "Elias had to tell them" at the knoll. "Each of them" at Sutter's gate. "Somebody had Elias by the sleeve" anchors the stove.
- **The plate.** The fence ends on "reached for more bread". The standing-over now sounds once, early; Pass A was preferred over Pass B. The build is updated.
- **Canon L345.** Her laugh at the fence is restored: "he heard her laughing at it in the kitchen".
- **Dates and knowledge.**
  - "since November" became "since the government came upriver"; he came up in December.
  - Merritt's grace no longer claims Sundays Elias never saw.
  - "since Wednesday" and "the third night" fix the days.
- **Agency and bridges.**
  - At first sight in the boats he is taking people off, not watching.
  - The others come up from the chapel before the plate.
  - He goes back down to the boats after the fort.
  - The yard's boats come "in tow of a river steamer".
- **The fear of water** (Pass B). He looks at the water "a moment longer than the job needed" before going over the side. It is never named.
- **The knoll's last bet** (Pass B: unreadable). The man in the buffalo robe is the whaleboat's own man, seen that morning "wrapped in something shaggy" in its stern. Elias knows the robe and whispers that this one came off no roof, and the riverman pays him the pinch.
- **Walk-ons** (Pass A M5: one shape repeated). The agent, the woman at the hotel, the grandmother and the miner are recast. The miner's tag is changed to avoid a clash with 1.1.3 ("shirt"). A boarder (sells hardware) is added, and Pruett is given his saddler's cracked knuckles.
- **Echoes.**
  - "ran" (four times in one paragraph) and "in the night" (four times in the boats) are cut back.
  - "said something to", the two long graces, "three", "Christmas", "to the wrist", "brown and", "the smoke went straight up" and "could not place him" are varied.
  - The coat drips and steams only at the end.
  - The nose and Pruett's grace are reworded away from 1.1.1's phrasing.
- **Cut:**
  - "snow water, out of the mountains" (unsourced), now "cold enough to stop his breath";
  - Ybarra's wife;
  - "he found";
  - "the Stockton road" (never named in the book), now "the road south";
  - the cornflower's wheatfield (stock).
- **Declined** (Pass B): explaining why the Merritts came west and how she found his lodging. Chapter 18 is locked on it and canon L345 governs.

**Checks on r2:** outline 0 errors; Elias 10.9% of sentences over forty words (band 8–12), mean 20.9; tics and four-word phrases clean; walk-on caps 0; canon lint clean.

**Lengths:**
- the-fence: about 720 words against 550, over its band (+31%). The excess is the reintroductions of Pruett and Merritt, the mission's arrival and the view down to the water, which the rules keep. Flagged for the author.
- the-boats: about 1,315 (target 1,300).
- the-stove: about 455 (target 550, inside the band).
- The chapter: about 2,490 against 2,400.

**G3 doc (r2):** [Pacifica 1.1.4 · Chapter 19 · The Flood (r2)](https://claude.ai/artifact/FSBZcHN7vSF5TgBpVSeVEk) (doc 74e40b70-708f-4bc5-b180-0b76488a68a5, body bd78a000-0461). Awaiting the author's read. r1 had no doc.

**Resume here (superseded 15:30):** G3 on chapter 19. When the author says he is done, read every comment thread on the doc, apply them in one revision, reply in each thread, then draft chapter 20 on his word.

### Chapter 19, r2 → r3: an outside review forwarded by the author (19 December 2026, 15:16)

The r2 doc had no comment threads. The review protects the rail exchange, "It went a moment ahead…", the bread ending, the parrot, Sutter's yard, the look at the water, the buffalo robe, Ybarra and the board, and "worked and was not his". Its four fixes and one sightline note are applied:
1. **The fence.**
   - Pruett's paragraph is cut to what places him: Caleb's messmate on the Jornada, a saddler out of San Antonio, by the Gila road on Caleb's letter, boards here, going home to his mother. The pot, the two wagons and the freighting are cut; his own line shows the freighting.
   - Merritt's overland clause is cut (it repeated Independence).
   - Abigail is back at the table with one line, my choice over the review's pie sample: right after Merritt catches Elias at his nose, "It healed about as straight as your rail," which ties the nose to the rail and to her "You broke my father's nose" (chapter 18).
   - The cornflower line now sits in her look.
2. **The boats.** "the whaleboat's men" becomes "the rivermen" (canon L350's word) at the jeer and at the betting. "They had kept one man back for the last" makes the man in the robe a ringer.
3. **The stove.** "the way she had looked at the rail" is cut; it undercut the grave moment.
4. **The stove breathes.** His fingers fail on the buttons and she undoes the coat herself; she stands a moment with the wet coat and does not hang it up while the women ladle behind her. The river is not named.
5. **Sightline.** "on a rope" is cut from the view a mile off.

Small fixes: "spoon" was twice in two sentences; "kettles" three times in the stove.

**Checks:** outline 0 errors; Elias 9.8% of sentences over forty words, mean 20.4; four-word phrases clean; walk-on caps 0.

**Lengths:** the-fence about 700 words (target 550, +27%, still flagged); the-boats about 1,320; the-stove about 500; the chapter about 2,520 against 2,400.

**G3 doc (r3):** [Pacifica 1.1.4 · Chapter 19 · The Flood (r3)](https://claude.ai/artifact/AhBFLgwoZh81Sc4b5vh5Ln) (doc 4e7e5056-9366-4f83-b9ef-2d159827131b, body 49d8c98e-a717). The r2 doc is kept as the record of its round.

**Resume here (superseded 23:40):** G3 on chapter 19 (r3). When the author says he is done, read the r3 doc's comment threads, apply them in one revision and reply in each; draft chapter 20 on his word.

### Chapter 19, G3 note on r3 → r4 (author, 19 December 2026, 23:11)

> "I feel like the flood scene is altogether too orderly. Everyone sees it coming, they calmly break bread while discussing it in the normal run of their meal, and build fixtures jokingly in preparation for it after having measured the levels and seen it coming from a mile away. Nobody seems all that surprised to see the new capital of the republic underwater, they all just proceed dutifully to do the work of rescuing people or being rescued. The scene is full of great details, but it reads more like a city official's report than a thrilling close third person account of a force of nature. It needs more Joseph Conrad riot energy and it needs to come across as genuinely unexpected and chaotic."

**Rule for the section.** Nobody in Sacramento sees the flood coming. The Christmas water had gone down after 1 January, and the week was dry (Bancroft VI, p. 453). The surprise is historical.

**the-fence (r4):**
- The river talk, the daybook of heights and the standing water in the view are cut, and the far post now leans where the hogs scratch.
- The view shows a capital a year old, dry and building.
- At dinner a boarder crows over the corner lot on Second at four thousand (Merritt: treasure on earth; the boarder: "all mud and no moth"), and Pruett has both wagons loaded for the camps and goes Thursday. Both pay off in the flood.
- This supersedes R2's "the Christmas water standing in the lower streets".

**the-boats (r4):** rebuilt; target raised from 1,300 to 1,900.
- *The night.* It opens in the dark on the night of the 9th: a man shouting that the river is in the town, another laughing at him, and the laughing stopping. Elias wakes to his street moving, and the water follows his landlady up the stairs without a sound. He goes along the house fronts like a man on a ledge and out all night in a hulk's boat with an old Norwegian ship-keeper. The night will not hold still: a gambling tent, a cow and calf, a pie-shop galley, a pistol on a roof, three men fighting for a place, a woman calling one name. The Methodists' chapel goes by off its blocks (R3).
- *The morning.* First light shows the capital of the Republic standing in the river; an Assembly clerk on the frame house's ridge with the journal asks whether the Republic has a boat to spare. The list is begun on the hulk's deck because of the woman, with names shouted at him all at once. A steamer comes up J Street (Bancroft) and the roofs cheer her; he sends to Carquinez by her.
- *The day.* The squatter and the agent quarrel until the parrot ends it.
- *The knoll.* The woman finds her name on the list.
- *The yard's boats* arrive on the 11th, which is what the river's sixty miles allow. L350's column ("a boat, a steersman and a list") comes with them, in the-stove's opening.
- *Kept:* the details the author called great.

**the-stove (r4):** opens on the column since morning; Ybarra is introduced there.

**Checks:** outline 0 errors (seven walk-on tags re-cut for the register); Elias 10.1% of sentences over forty words, mean 22.1; four-word phrases clean; canon lint clean.

**Lengths:** fence about 720, boats about 2,045, stove about 525; the chapter about 3,300 against 2,400. The rise is the author's flood.

Pass A (with the author's note in its packet) and Pass B are run on r4 before the author reads it.

### Chapter 19, r4 → r5: Pass A and Pass B on the rebuilt flood (19 December 2026, 23:45–00:15)

Both reviewers found that the first four paragraphs of the-boats answer the author's note. After that the scene slid back into report: a topic sentence and a 142-word list for the night, no shock at dawn, a clock in the paragraph openers, a procedural hospital, and a bet the blind reader could not follow.

**Applied in r5.**

*The night:*
- The night is now action with Elias's hands in it: the gamblers drag at the gunwale until the Norwegian beats their hands off; the pie-shop galley strikes them amidships, with its candle and a shelf of dry pies; a pistol ball goes into the water a yard off; the fight for the last place is played as it happens.
- Elias takes the child at the window.

*The dawn:*
- The clerk shouts ("Where's the government? Has the Republic got a boat?").
- Elias knows the town's plat by heart and cannot find a street in it.

*The day:*
- The clock openers are cut.
- The steamer's wash swamps their boat to the thwarts.
- The hospital is now one fevered man he carries down the stairs.
- The civic summary of the lists is cut, and people read the list over his shoulder at Sutter's gate.

*The bet:* spelled out. Who backs whom, why a miss is his to pay ("the rule they had made"), and the gouger exposed by name and price while the knoll roars.

*Smaller fixes:*
- It rains from Tuesday, and the flood comes on Wednesday.
- The column is Elias's own act on the third morning, and the list board is introduced.
- At the fence: the mission's house is glossed; his Sundays are explained ("they had their church and he had his godfather's, which he did not go to either"); she gets "an ox in the pit" (Luke 14:5); "At fifteen" and the nose recap are cut, which they had told for the third time.
- The mouth-corner formula is reworded, and the walk-on shapes and the "as if" doubles are varied.
- The miner's line now reads "the man the licenses came from".
- Sutter's yard gets a mule.

**Checks:** outline 0 errors; Elias 11.2% of sentences over forty words, mean 22.3; four-word repeats clean apart from "thirty dollars the hour", which is kept as the punchline's callback; walk-on caps 0; canon lint clean.

**Lengths:** fence about 727, boats about 2,314 (target raised to 2,300), stove about 534; the chapter about 3,575 against the 2,400 planned. Flagged to the author.

**G3 doc (r5):** [Pacifica 1.1.4 · Chapter 19 · The Flood (r5)](https://claude.ai/artifact/1JxzCh2zopULsRaupmrqPU) (doc 02822596-cf79-4202-8e2e-b2c30ae7741f, body 36c6f059-89c5). The r4 draft had no doc.

**Resume here (superseded 20 Dec, 05:20):** G3 on chapter 19 (r5). When the author says he is done, read the r5 doc's threads, apply them in one revision and reply in each, then draft chapter 20 on his word.

### Chapter 19, r5 → r6: the author's edits and note (20 December 2026, 05:02)

**The author's own edits in the r5 doc, carried into the repo:**
- "our table" replaces "a Methodist table".
- Pruett's paragraph is cut to the Gila road and the boarding.
- The flood scene now opens on a dream: "wrestling with a sea creature, half lion half snake, as long as four men and white in a brown body of water".
- The galley "sold pies from"; the man on the next roof "shouted at him to stop or be shot".
- The three men fight "for a place on the already full boat", and "The two let go of the boat".
- The chapel is "the one Merritt and the rest had bolted together".
- The woman's payoff on the knoll (finding the name on the list) is cut.

**Copyedits to the author's lines:**
- "That night" becomes "On Wednesday night". "That night" would follow straight on from Sunday dinner, and the flood comes on the 9th.
- "half lion, half snake".
- "under his window" replaces "under Elias's window", since Elias is already the sentence's subject.

**The note:**

> "This version is much better, but it starts to get repetitive after a while. The paragraph with the squatter and the agent and the parrot changes the tone and might be a good place to cut to the next scene, where they pull up to Sutter's carts. Also the Norwegian should have a name in this scene that's all about Elias getting people's names."

**Applied:**
- The-boats now ends on the parrot (target 1,600).
- A new scene, **the-knoll** (10 January, Elias, about 735 words), opens at Sutter's carts.
  - Its first line is the fevered man begging Elias's pardon as he is lifted in, which is the hospital reduced to one man.
  - Pruett comes in behind with his wagons lost and his name on the tailboards (L350).
  - Then Sutter's gate, and the knoll's bet.
  - "He's no boatman," now said by the riverman pocketing the silver, "but he knows a roof" (L350).
- Cut: the corner of Second Street (Elias over the side, already covered by the steamer swamping them) and the hospital stairs.
- **The Norwegian is Halvor Lunde** (invented; one section). His is the first name on the list: Elias has to ask him for it after a night in the same boat, and Lunde spells it "with an oath between the letters".
- 1.1.4 now has twenty scenes, not nineteen (the brief's §2 table is the G1 record and is not changed).

**Checks:** outline 0 errors; Elias 10.6% of sentences over forty words, mean 21.8; four-word repeats clean apart from "thirty dollars the hour" (the callback, kept); walk-on caps 0; canon lint clean.

**Lengths:** fence about 685, boats about 1,540, knoll about 735, stove about 535; the chapter about 3,500.

**G3 doc (r6):** [Pacifica 1.1.4 · Chapter 19 · The Flood (r6)](https://claude.ai/artifact/8kgmpk7RbvHLXE5Mh3pnpZ) (doc 3ec976ae-4900-4786-a61b-44478fcd5e92, body c9e6fd4f-ad6b).

**Resume here (superseded 05:25):** G3 on chapter 19 (r6). On the author's word, apply his threads, then G3 is passed and chapter 20 is drafted.

### Chapter 19, r6 → r7: two more calls in the r6 doc (author, 20 December 2026, 05:20)

- **Lunde.** The asking and the spelling are cut. The list now reads "The first name on it was the Norwegian's, Halvor Lunde."
- **The knoll.** "He got most of them" and the miner now come before the riverman's line, which reads "pocketing his pouch of dust".

The repo is synced to the doc (draft r7; the r6 doc holds the same text). Checks: outline 0 errors; Elias 10.7%, mean 21.7. The chapter is about 3,470 words.

**Binding for the chapters still to come** (G3, from the author's notes on chapter 19):
- Disasters and crowds are never orderly. No one sees them coming unless canon says so.
- A scene must never read as an official's report: no procedure narrated as procedure, no clock in the paragraph openers.
- Cut a scene where its tone turns, rather than running on into repetition.
- People Elias deals with get names.

**Resume here (superseded 05:41):** the author's word on G3 for chapter 19, then chapter 20 (The Paper).

### G3 passed (author, 20 December 2026, 05:41)

> "Chapter 19 passes with the last of the edits i just made. You can go ahead and draft chapter 20 next"

The author's last edits in the r6 doc, synced as r8:
- the dream's water is "a wide brown water";
- the pistol on the roofs is cut;
- the stove opens shorter, with an unnamed steersman; Ybarra and the sentence about the yard's boats and the column are cut;
- the kitchen line is "since yesterday".

L350's column ("a boat, a steersman and a list") is now left implicit. Ybarra no longer appears in the section.

Checks: outline 0 errors; Elias 10.3% of sentences over forty words, mean 21.5; canon lint clean.

Chapter 19 stands at r8, scenes drafted, until G4. The G3 notes recorded above bind chapters 20 to 24.

## 20 December 2026, Stage 4, chapter 20 (The Paper)

The author, after G3: "Chapter 19 passes with the last of the edits i just made. You can go ahead and draft chapter 20 next".

**Drafting packet additions** (PROCEDURE.md, Stage 4, item 1):
- **First appearances:**
  - *the accession men*, glossed once in half a clause (§7 pin).
  - *the first paper*, glossed once in POV as what the bill's "declared his intention" means (§7, the three papers).
  - *Wiley Fentress*, the member for Tuolumne: the hostile member, named under the G3 rule that the people Elias deals with get names (invented, this section only, no ID; the name is free in the registry and the manuscript).
  - *the committee's clerk*, *the House's interpreter*, *the Californio members*, *Quiroz's cousins' boys*: walk-ons with particulars.
  - *Hollis*: the hardware boarder of chapter 19's `the-fence`, named in `sunday` because he speaks to Elias (same walk-on tag).
- **Reminders** for people the reader already knows:
  - *Quiroz*: his squint (1.1.3, `13-the-bar.md`); the paper is the bar sheet, in Spanish and in Elias's hand, with the quarter and the undertaking against a tax on Sonorans and Mexicans.
  - *the bondholders' agent*: "narrow and dry", from `17-the-coupon.md`.
  - *Castro*: one of the seven; his refusal at the Carquinez bench in 1847 (`13-the-bar.md`, `the-deed`).
  - *Pico's cord and wax*: the sealed registry (`15-the-seal.md`).
- **Entry bridges:**
  - *the-committee*: Quiroz gives up the paper in the passage before Elias goes in.
  - *sunday*: the paper by Pruett's plate, the same week.
- **Particulars** (`research.md` §2 and R4): the front room of the frame house, the floor dried into ridges since the flood, the public's bench behind the rail, the witnesses' bench by the wall; the bill's fair copy with the chapter's one figure on it; the clerk's sand horn; the district office's certified copy; the San Francisco boat sounding at the landing.
- **Left on the shelf:** Green and the $16 of our world; the Legislature of a Thousand Drinks; the papers' names; the *Senator*'s fares.

**Drafted r1.**
- `the-committee`: 1,300 words.
- `sunday`: 410 words.

**Decisions in the draft:**
- The third part of the answer keeps canon's surveyor (his own name as a private surveyor in 1847, `13-the-bar.md`) and does not recall Castro's "what will the surveyor be called?", since `the-hairline` pays off only when he holds executive office (brief §5).
- The vote is the Californio side's alone, as L353 has it.
- Merritt's grace has had the Assembly in it since chapter 19, so the blessing is the usual one and what is new is its silence.
- Her father's chair is kept for chapters 22–23.

**Checks on r1:**
- outline: 0 errors, the 3 expected warnings.
- Elias: 9.3% of sentences over forty words, mean 21.2.
- Walk-on caps: 0.
- Canon lint clean.
- The four-word repeats were varied, except "the man who kept", which is the third part's point and is kept.

### Chapter 20, r1 → r2: Pass A and Pass B (20 December 2026)

**Pass A (canon and craft): adopted.**
- *Tumu guided, Quiroz read the bar* (`13-the-bar.md`). "The man who showed us the Mokelumne" is now "The man who read that bar for us".
- *The decree.* The district book's entries are of October 1848, when the gravels opened (`17-the-coupon.md`), so "entered before the decree" read as false. L356's sense is now on the page: the four claims "stood in the President's cabinet in April, before there was any decree".
- *Spelling and pronouns.* "program" (US spelling). "Quiroz kept his own end"; "behind Elias".
- *G3, never orderly.* The public bench jeers the Californios when the bill is lost, the chairman raps for order and gets some, and at the second part the room breaks into English and Spanish and a chair goes over on the ridges.
- *CR-111, single men.* One Californio member is named: Atanasio Ruelas of Los Angeles, invented, this section only; his mother is an Arizpe woman. He reads the sheet first, says the cousin line aloud and votes first, and the others follow him.
- *Hairline.* "when he held no office" is cut from the third part. The hinge is now in his own mouth, and Castro does not recall 1847.
- *Report-like passages.* The papers are a shorter list, and the Sonorans' case is in his mouth ("The assay office says so. I don't.").
- *Castro.* He is planted in the room with his sword, and he gets a beat before he answers: the interpreter, his face, Elias unable to read it.
- *The bill's figure.* It is "upside down to him" at the clerk's table, after a bridge into the room.
- *Quiroz's line.* Now "Say so, and it goes back in my shirt".
- *Sunday.* The charge is named once in narration ("the inside page turned down"). "Brother Hollis", as boarders are brothers (§7 pins). The checkers paragraph opens "she played him", so "That's three" is hers. Pruett looks "up the table from the foot". "because she was nearest" is cut. Merritt "kept his crooked nose over his plate". Abigail is seen: the corner of her mouth a beat before the joke (brief §4).
- *Smaller.* The seal's "term out with the old year" (research); "every newcomer without a first paper"; "brought it here"; Castro's flattery line trimmed to canon's shape; "had the head of their side"; folds and sats thinned.

**Pass A: declined or kept.**
- "The same pages lay on the table already" is kept, cut to its first clause, as the beat between the charge and the answer.
- The inventions are noted in the record: Castro up for the army's estimates (Commander-General, L462); the meetings now only "that spring"; Fentress gets no ID, since canon's later returns of the charge (1856) are "his enemies", not a named member; the boat's hour stays [V], as at Stage 3.

**Pass B (blind reader): adopted.** The reader followed both scenes and all three parts of the answer.
- *The two contradictions he found.* "Entered before the decree" and the order of Director and district book, fixed as above. The third part now says he printed his name, in the gazette's tables and over the pledge, after he took the Mines office at the end of 1848.
- *Where Elias is.* "He took it in with him to the front room, where the House sat that morning as a committee to hear him."
- *How the tax works.* "An American who meant to stay could be out of it with a first paper in an afternoon. A Sonoran who went home to Álamos every winter could not."
- *The broken sentence.* "more royalty for every man on them than any bars in the country".
- *Two of the cousins' boys,* since chapter 17 has three.
- *"a newspaper"* at Pruett's plate.
- *The boat.* It is now concrete: "past his yard at Carquinez in the dark, and tied up at the City with the week's mail".
- *Fentress.* He no longer repeats the agent's line: "April, gentlemen. Half a year before there was a decree."

**Pass B: kept.**
- "$20" in numerals, the chapter's one figure (§7 pin).
- No earlier setup of the bill in chapter 19: the camps' meetings carry it here.

**Checks on r2:**
- outline: 0 errors, the 3 expected warnings.
- Elias: 10.2% of sentences over forty words, mean 20.8.
- Repeated four-word phrases: none; cross-section echoes: none.
- Walk-on caps: 0.
- Canon lint clean.
- the-committee is about 1,360 words, sunday about 420.

The author's reading copy is the Claude Doc "Pacifica 1.1.4 · Chapter 20 · The Paper (r2)": https://claude.ai/artifact/4cNop6RLhXfVSdADUYbYYu (doc 1d3be314-b149-48b1-9bcf-7ed70a394c36).

### Chapter 20, r2 → r3: an outside review forwarded by the author (20 December 2026, 06:13)

**Adopted.**
1. *The third part.* The reviewer noted that the gazette prints Elias's name in its royalty tables and over the pledge, but not the April priority (`18-the-window.md`), so "where Mr. Fentress might have found it without paying for a seal" missed. The part now contrasts 1847's "nobody's business but mine" with "So I made it everybody's business": his name is in the public book, where any man may buy a copy, and in the gazette, and "That's how Mr. Fentress came to find it." The present tense keeps the October 1848 entries in their order before he took the Mines office.
2. *Why he came with his pages.* That week Fentress paid the district office for certified copies of the Director's titles, and the recorder sent Elias word of it the same day.
3. *A beat after Castro.* The interpreter gives the answer again in English "to a room where no chair was rocking", and Fentress calls no one else.
4. *Abigail's tell.* Chapter 19 (`the-fence`) already explains it, so here it is only "the corner of her mouth went".
5. *"the City" is London's* in `17-the-coupon.md`. The boat now ties up "at her wharf on the bay", since "San Francisco" is already in the sentence.
6. *Bonus.* "You'll have seen it" is now in direct speech.

**Declined.** The reviewer's wording "while the treaty was still at Washington" is not taken: nothing in the locked text puts the convention at Washington in April 1848, and the second part already says the claims stood in the President's cabinet in April.

**Checks on r3:**
- outline: 0 errors.
- Elias: 10.0% of sentences over forty words, mean 20.7.
- Repeated four-word phrases and cross-section echoes: none.
- Walk-on caps: 0.
- Canon lint clean.

The reading copy is "Pacifica 1.1.4 · Chapter 20 · The Paper (r3)": https://claude.ai/artifact/9TbUgGEeLyg9mKnQQnUxSM (doc 447fb1d2-c550-4710-a69e-dfd5d8368222). The r2 doc is superseded.

### Chapter 20, r3 → r4: the author's edits in the r3 doc (20 December 2026, 06:46)

The author: "A few edits from me to add please". Synced from the doc as made:
- Quiroz: "Say so," he said in Spanish, "and it goes away again."
- Fentress's waistcoat is no longer velvet. He "took out a sheet" with the seal and "put his copy away"; his walk-on tag is now "a waistcoat pressed for the session".
- The third part now runs: "In 'forty-seven my share was to stand in my own name, a surveyor's, and be nobody's business but mine. But since I took the Mines office at the end of 'forty-eight, I made it everybody's business." L356's reasoning about the keeper of a sealed registry is left implicit; the registry's report with Pico's cord lies on the table. Canon needs no change, since the storyline records the answer and the prose may compress it.

**Checks on r4:**
- outline: 0 errors.
- Elias: 10.1% of sentences over forty words, mean 20.7.
- Repeated four-word phrases: none.
- Walk-on caps: 0.
- Canon lint clean.

## 20 December 2026, Stage 4, chapter 21 (Sonora)

The author: "Go agead and proceed with ch 21" (06:50). Chapter 20 stands at r4.

**Drafting packet additions** (PROCEDURE.md, Stage 4, item 1):
- **First appearances:**
  - *Sonora*: glossed once as the camp the Sonorans opened the spring before last and named for home (§7).
  - *Dorsey*: the district recorder, with his spectacles pushed up into his hair.
  - *Nathan Pell* of Pike County: the claim-holder with the tobacco tin.
  - *Ramón Ochoa* of Ures: the Sonoran whose claim adjoins Pell's at a blazed cottonwood.
  - Walk-ons: the chairman with a cowbell for a gavel, the whiskey seller, the man with the pamphlet, a man at the back.
  - Dorsey, Pell and Ochoa are invented, this section only, and named under the G3 rule.
  - *Knight's Ferry*: on the Stockton road, where the sheriff borrowed his mule.
- **Reminders:**
  - *Caleb*: his Olompali wound through the top of the left shoulder (`01-olompali.md`); "slow with paper" (`13-the-bar.md`).
  - *The renegade dragoon*: in the Eastern papers since Frémont's trial (`14-queretaro.md`, `london-and-washington`; I-1).
  - *Pruett*: his mother's peach trees and their borers (`05-jornada.md`); his name on the tailboards (chapter 19, `the-knoll`); his Spanish from eleven years selling saddles at San Antonio (`06-tlatelolco.md`).
  - *The first paper* (§7).
- **Entry bridges:**
  - *the-meeting*: Caleb rode in with Dorsey and the register a day ahead of the posse. The night before, Dorsey's table stood in the hotel's front room for entries, where Pell came in.
  - *the-stockton-road*: the next morning, at the bottom of the street where the Stockton road comes in.
  - *the-summer*: the accession men's pamphlet, which was already going round the meeting.
- **Particulars** (`research.md` §2 and §3, C1): the adobe church in the Sonorans' upper end; the patrón's parties (Pitt), given as the Americans' grievance; the pamphlet's printed title; the Act's survey and interim rent; Pico's sentence.
- **Left on the shelf:** our world's tax and the Mormon Gulch men; the *Herald*; our world's riot and its names; the levee figures.

**Drafted r1.**
- `the-meeting`: about 1,020 words against 1,200.
- `the-stockton-road`: about 485 against 400.
- `the-summer`: about 425 against 350.

**Checks on r1:**
- outline: 0 errors, the 3 expected warnings.
- Caleb: 2.8% of sentences over forty words, mean 14.1, 28% under eight words, "which" 0, no Elias words.
- Chronicler: 15% over forty words, mean 21.4, 10% under eight, semicolons 2.3 per 1,000.
- Walk-on caps: 0.
- Canon lint clean.
- The finding aid gains the quotation "Extracts" (`accession-pamphlet-1850`).
- The only four-word repeats left are the two entries' parallel wording, which is deliberate.

### Chapter 21, r1 → r2: Pass A and Pass B (20 December 2026)

**Pass A (canon and craft): adopted.**
- *"the district book".* "The register" is the land register of 1852 (G2 decision 2), and the Chronicler now writes "the land register".
- *Caleb's office and Dorsey's.* Now on the page: "since they made him license commissioner for the southern district"; "the recorder, Dorsey".
- *The posse turns the meeting* (L359). The men the meeting chose watch it ride in from the gallery rail, then go up to the bars with their shovels.
- *The beating.* The two were beaten in the night in a gulch below the American Camp, and the posse rode by them in the dark. The posse is storekeepers and their clerks, so the beaters are not among them.
- *The sheriff is named:* Burrell, invented, this section only.
- *`the-summer`* is held to about 360 words, against the short form's 350 (brief §0). The background papers give provenance or a clause, and the pamphlet's believers and the squatters' silence are kept.
- *§7.* "favor", "installments", *patrón* in italics.
- *Slope-silence.* The Olompali wound now pulls in the Stockton road's lift, not in answer to the jeer. "It had never wanted an answer yet."
- *G3, never orderly.* Names are shouted, a man is pulled back off the steps, the whiskey man goes on selling, and the vote is "voted every foreigner without a first paper off the Sonoran bars by Sunday, tools and all".
- *Pruett's account* is in his own words.
- *The Jornada tie.* "Caleb took the older man under the arms, and Pruett came round and took the other side." This is the Jornada's own sentence (`05-jornada.md`) with the roles turned, and the place stays unsaid. It is the author's call.
- *Names.* The younger Sonoran gives his name, Nicanor Tapia, invented, this section only.
- *Smaller fixes:*
  - fewer sentences opening "Then";
  - "no good to anybody" in place of a tic;
  - "Reading it out was Pell's notion";
  - fewer "same"s, with "Same tree" kept;
  - "The accession men were in a hurry of their own";
  - the creek set up;
  - "When he stepped to the table";
  - the man at the back takes his paper from his boot top, since a hatband would bring back the hats;
  - the store words thinned;
  - CT-FREMONT in `mentioned`.

**Pass A: kept.** "on the Director's figures" stays without a provenance clause. The finding aid's creator line for the Act records it, the Assembly on the Director's figures, though the statute itself does not say so.

**Pass B (blind reader): adopted.** The reader understood all three scenes, the man at the back as he was meant (the jeerer or one of his, keeping his title), and the peaches as Caleb's acknowledgment.
- *Clarity.* The recorder and the book, Caleb's job, the blocking at the table, the forward reference in "It was Pell's notion", and the vague "the other thing" ("an American with a rifle and a Sonoran's good ground").
- *Place and pronouns.* The camp's two ends ("come up from their own camp down the creek"); "the land register"; the riot return's "held the titles".
- *The bridge.* "a northerner's godson, Alvarado's" (`09-sonoma.md`); "He kept the grievance"; Pell's tin not repeated on the road.

**Pass B: noted.** The declined presidency told through a letter is the card's rule: the refusal is reported by the record, never staged (brief §2).

**Checks on r2:**
- outline: 0 errors.
- Caleb: 2.9% of sentences over forty words, mean 14.7, 28% under eight words.
- Chronicler: 12.5% over forty words, mean 22.6, 6% under eight.
- Walk-on caps: 0.
- Canon lint clean.
- The finding aid's "Extracts" quotation is withdrawn with the sentence that quoted it.
- The four-word repeats left are the entries' parallel wording and the whiskey man's return, both deliberate.

**Inventions later chapters must honor:**
- Dorsey, Pell of Pike County and Ochoa of Ures.
- The blazed cottonwood.
- Sonora's hotel gallery and its adobe church.
- Sheriff Burrell and his borrowed mule.
- Three attackers, one a Stockton teamster in a red shirt, named to the sheriff.
- Nicanor Tapia.
- Pruett's repainted, flood-stained wagon.

Canon still owed for L359: the circuit trial, the families who leave and the most who stay.

The reading copy is "Pacifica 1.1.4 · Chapter 21 · Sonora (r2)": https://claude.ai/artifact/W8C41h3d5cG3rFLtVtVqLo (doc ebda09dc-a778-407e-a75e-9a85d4feed8c).

### Chapter 21, r2 → r3: the author's edits in the r2 doc (20 December 2026, 07:35)

The author: "I made a couple of edits in the doc." Synced as made:
- The jeer is now "There's the renegade!" The rest of it is carried by "since Frémont's trial" and by "whether he meant to shoot them too". The `renegade-dragoon` payoff stands, since L359's "jeers him as the renegade dragoon" is a description, not a quotation.
- The Occupancy Act now "shows what August was about without mentioning it".
- "No paper says whether he wanted it." is cut. The card's limit holds by silence, since nothing in the passage concludes whether he wanted the chair.

**Checks on r3:**
- outline: 0 errors.
- Caleb in band.
- The Chronicler's passage is 350 words exactly.
- Its share of sentences under eight words is now 0, against the section's band of 6–14. That band is the section's, and C2 and C3 are still to come, so the author's cut stands.
- Canon lint clean.
- Walk-on caps: 0.

### Chapter 21, r3 → r4: an outside review forwarded by the author (20 December 2026, 07:45)

**Adopted.**
1. *The exposition freeze after the jeer.* The street stays live while Caleb walks the book through it to the hotel steps. The *patrón* grievance is shouted at the whiskey barrow, so the losing side's reason is heard as anger, not given as narration; it carries the scene's one figure in a man's mouth ("Thirty of 'em to a bar"). Caleb's fairness is two short sentences. The Pell flashback is two sentences at the foot of the steps.
2. *Weapons and Caleb's eye.* The street has pistols, rifles at the gallery posts and new pick handles from the hardware store. The women are inside the Sonorans' church, and the men watch from its step across a short stretch of empty street. Caleb has left his pistol at the livery on purpose and is the only man there with nothing on his belt. "He had been a dragoon long enough to know a crowd by its noise, and this one had not gone over yet." The unsaid holds: nothing says whose name the jeer is.
3. *The turn is a struggle.* A man from the barrow comes up the steps with a pick handle to shut the book. Caleb keeps his finger on Pike County, Missouri, and two men behind him hold him back to hear Pell's entry ("It's me," Pell said). The crowd collides in direct speech: "That's a Mexican's paper!" / "It's Dorsey's paper, you damned fool."
4. *The crowd splits.* The claim-holders go quiet and leave, and the man at the back buttons his claim paper away. The knot round the barrow with no page in any book does not go quiet. One of them, a man in a red shirt with a bullwhip over his shoulder, spits and looks down the road toward the American Camp. The Sonorans have not gone inside. This joins the meeting to the beating, and to Pruett's "I know the red shirt", without underlining it. The posse next morning finishes what the claim-holders began (L359).
5. *The Stockton road.* The older man's flour sack is dark under his head. The gallery-rail men watching the posse are now the men the posse turns.

The stop in the-meeting's `build` is amended: the knot that does not go quiet, and the Sonorans not gone inside.

**Checks on r4:**
- outline: 0 errors.
- Caleb: 2.7% of sentences over forty words, mean 14.4.
- Walk-on caps: 0.
- Canon lint clean.
- Lengths: the-meeting about 1,100 words, the-stockton-road about 485, the-summer 350.

The reading copy is "Pacifica 1.1.4 · Chapter 21 · Sonora (r4)": https://claude.ai/artifact/Mcz1w1peJirRog4dewiRCJ (doc a6fcf14a-80a6-4da2-bfd9-5302f6065b57). The r2 doc is superseded.

### Chapter 21, r4 → r5: the print of Olompali (author, 20 December 2026, 07:50)

The author: "And didn't we want to plant a depiction of Elias leading the lancers' charge in this scene? Or is it too much?"

He had decided it earlier, and the 1.1.4 brief had dropped it:
- Canon L266 (CR-108 D-42): a San Francisco lithographer sells a print of Olompali showing Elias mounted at the head of the lancers. He was on foot, on the flank. No office issues it, and asked, Elias says where he stood. It sells anyway and hangs in camp stores.
- The author, 12 December: "Keep the lithograph for the later scene", the back-reference in Sonora's camp store in 1850, subtle and not the scene's focus (CR-108-R1).

Planted in three sentences in the quiet Pell beat, not in the live street: "Behind the bar in that room hung a print of Olompali from a San Francisco shop, with Elias mounted at the head of the lancers. Elias had been on foot. Caleb had told the barkeeper so, and the barkeeper said they sold better with him up."
- It sits beside the jeer, a false hero for Elias and a false name for Caleb from the same morning, and says nothing of whose name the jeer is.
- The slope is not described (`slope-silence`).
- The Chronicler's one line setting the print against the Roll of Deeds (CR-108 §A4) is still owed, for a later Chronicler passage.

Checks: outline 0 errors; Caleb in band; canon lint clean. The r4 doc carries the change (retitled r5): https://claude.ai/artifact/Mcz1w1peJirRog4dewiRCJ.

### Chapter 21, r5 → r6: the author's edits in the r5 doc (20 December 2026, 08:34)

The author: "ok with my edits". Synced as made, in the-meeting only:
- After the jeer comes Caleb not looking round, his commission, the Eastern papers and the dragoon's ear. Then he walks the book through the street.
- The crowd's grievances are in its own voice: "They got the best bars first, they pack the dust back to Mexico every winter, Sacramento killed the twenty dollars." Then "Much of it was true."
- The gloss now reads "the camp they had opened the spring before last and named for home".
- The night before and the print are now in Dorsey's board office, under the map of the creek. The print has "Elias drawn at the head of the lancers, the way the shops sold it". Caleb's correction ("Elias had been on foot") and the barkeeper are cut.
- The man whose claim is in the book looks back toward the newcomers round the barrow before he says "My claim's in it", quietly.
- The barrow knot "went on cursing the book". The comma after "anybody's" stands as typed, pending the author's word.

**Raised with the author.** The print now hangs in the district recorder's office. CR-111 H-8 and CR-108 D-42 say no office of the Republic issues or repeats it, and canon hangs it in camp stores. A commercially bought print on an officer's wall is not issuing it, but it is the closest the Republic comes to repeating it.

Checks: outline 0 errors; Caleb in band; walk-on caps 0; canon lint clean.

Chapter 21 stands at r6 with the author's OK. It waits for G4 with the rest of the section.

### Chapter 21, r6 → r7: where the print hangs (author, 20 December 2026, 08:38)

The author: "I was thinking the americans might not want such a depiction at their bar. But you're right that it doesn't belong in an office of the republic either, at least not explicitly on page. So where should the idea come to him? You can remove the stray comma."

The night before and the print are now in the Sonorans' store by the church. Caleb and Dorsey ate their supper there, and Dorsey sat on afterward taking entries. The storekeeper keeps the San Francisco print behind the counter. Pell, an American, walked up into their end of the camp to look at his own page, and stood under it turning his tin until he said it.
- It fits canon's camp store (L266) and the Sonorans' regard for the Director who stood against the twenty dollars (CR-109).
- It keeps the print off an American wall and off an office of the Republic (CR-111 H-8).
- It shows Pell crossing the street before the meeting does.

The stray comma after "anybody's" is removed. The r5 doc carries both changes and is retitled r7.

Checks: outline 0 errors; Caleb in band.

### Chapter 21, r7 → r8: the print as background (author, 20 December 2026, 08:40)

The author: "I don't want to bloat the paragraph unduly and I want the print to exist simply as background, not as its own sentence." The Pell paragraph is back to three sentences. The print is now a phrase in the sentence about Dorsey's entries: "taking entries under a San Francisco print of Olompali that had Elias drawn at the head of the lancers, the way the shops sold it". The doc is retitled r8.

## 20 December 2026, Stage 4, chapter 22 (The Mission House)

The author: "Ok please go ahead with chapter 22." (08:48). Before starting, his tense fix in chapter 21 ("they packed the dust back") was synced.

**Drafting packet additions** (PROCEDURE.md, Stage 4, item 1):
- **First appearances:**
  - *Manjirō*: "John Mung" at the counter and on the slip, "Manjirō" from then on (§7). His particulars are from research §2: Fairhaven, the captain, the schoolmaster, the cooper's trade.
  - Walk-ons: *the Mines office clerk* with his hare's foot; *a Missourian in the line*; *the sexton* in his Sunday coat; *the other burying parties*; *a woman of the congregation* with her bonnet box.
- **Reminders:**
  - *the Plutarch*: the darning thread of the winter of 1837 and "wipe the grease off your thumbs" (`merritts-room`, 1.1.1).
  - *the room over the kitchen.*
  - *Hollis*: the boarder of chapters 19 and 20.
  - *the chapel*: carried off its blocks in the flood (chapter 19).
  - *her father's chair* (L366).
  - *the fence* (chapter 19).
- **Entry bridges:**
  - *manjiro*: at the counter of the Mines office on Second Street, early September.
  - *the-grave*: the burying ground on Sutter's ten acres, the morning after Merritt's death, in the worst of the cholera (R5).
  - *the-thread*: the mission's parlor on the watch night, the last night of 1850, with the boarders at the chapel. January is bridged in a sentence.
- **Particulars** (`research.md` §2): Manjirō's 1850; the cholera's October and November and the burying ground; tar burned against the air. No figures appear on the page.
- **Left on the shelf:** the cholera's figures; the price of coffins and the lodges that paid for them; the *Eliza Warwick*'s name and its day.

**Drafted r1:**
- `manjiro`: about 590 words against 550.
- `the-grave`: about 500 against 550.
- `the-thread`: about 820 against 1,000.

**Checks on r1:**
- outline: 0 errors.
- Elias: 9.3% of sentences over forty words, mean 19.3.
- No four-word repeats and no cross-section echoes after variation.
- Walk-on caps: 0.
- Canon lint clean.

### Chapter 22, r1 → r2: Pass A and Pass B (20 December 2026)

**Pass A (canon and craft): adopted.** Canon and the locked text hold, and none of the three unsaid things leaks.
- *MUST.*
  - The thread's opener stays in Elias's sight: "Her thumb went down the spine of the book and stopped."
  - The midnight bell no longer opens a paragraph.
  - The ten acres become "the ground Sutter had given for burying", so the grave scene has no figure.
  - "Within the month", since the watch night is the year's last.
  - Two names, invented, this section only: Rourke, the Mines office clerk; Sister Lusk, the neighbor.
  - Elias hears Fairhaven and comes forward, not as a bystander.
- *SHOULD.*
  - Manjirō is heard in direct speech: the law, "My mother is there", the pew.
  - "the steamer", not "her".
  - The burying ground is less orderly: Odd Fellows arguing over a coffin that will not go in.
  - "Come up".
  - Pruett's coat is cut, and "his own purse".
  - The alibi is no longer explained before she uses it.
  - "It was not why he came" is cut.
  - The voice profile is no longer stated ("his eye going from one open hole to the next").
  - Repeats varied ("Elias let it stand").
  - He answers her "Eli" with "Abigail", so the turn is mutual and still unguarded.
  - "farther than the kitchen"; "gone on the table".
- *COULD.*
  - "the knot … tied twice over".
  - "a Yankee whaler's, all flat New England vowels".
  - Manjirō's own face.
  - The coat question in her own short lines.
  - Her Scripture, bent: "The Lord found Jonah in a fish. He can find me in the parlor."
  - "nearly ten years out".

**Pass A: not taken.** Manjirō's promise to write from Honolulu, since a letter would be a new commitment for 1.1.5.

**Pass B (blind reader): adopted.** The reader followed the counter, the coat question, the fence answer, the watch night as the turn to lovers, and the gate.
- The ambiguous "her" (the steamer).
- The vague "the rest" ("the moon and the two stars").
- The sexton's spade is in the heap beside the grave.
- "never looked at the sexton" cut.
- The scene-three point-of-view slip.
- "money", not "coin", so the scene does not commit on the Republic's coinage beside chapter 18's ingots.
- "at your back step", since the back way would not bring him to the front.
- A flare taken back before the turn: "Hush. You'll wake Father."

**Inventions later chapters must honor:**
- Rourke, and the Mines office's counter at Sacramento.
- Manjirō on the American River, nearly ten years out, and the boat he means to buy at Honolulu.
- Merritt three nights sick, laid out by her.
- The borrowed black dress.
- Hollis reading John 11:25.
- Her answer of the water and the fence.
- The chapel back on its blocks in the spring, a little out of true. Research R3 gains this.
- The spectacles on the mantel.
- The watch night as their first night.
- "Abigail" in answer.
- Sister Lusk and the back step.
- Merritt's books not to be sold.

**Checks on r2:**
- outline: 0 errors.
- Elias: 8.2% of sentences over forty words, mean 18.6.
- No four-word repeats.
- Walk-on caps: 0.
- Canon lint clean.
- Lengths: manjiro about 555 words, the-grave about 480, the-thread about 830.

The reading copy is "Pacifica 1.1.4 · Chapter 22 · The Mission House (r2)": https://claude.ai/artifact/7kAHoTh8LUYzsh4BfW6KrQ (doc 369d89fe-2805-4fa1-ad2d-8697cc729111).

### Chapter 22, r2 → r3: the author's notes (20 December 2026, 09:22)

**Adopted:**
- The back way belongs to the lovers only. On the watch night "Elias was there because she had not gone", so "Within the month he knew the back way and the hour" is the new habit. The author's "Elias had come up" echoes 1.1.2 ch7, 1.1.3 ch17 and ch20, so it is "was there", beside "He was in the chair".
- "He did not want to get up out of the chair" is cut. It read as seat manners in her father's chair. "After a moment she stood and put the book on the mantel", and since she is standing, the bell line is "Neither of them moved to listen to it".
- The sightline at the gate: she sews "on the step in the sun", and Elias "stood back from the parlor window", so he sees the bitten thread and is not seen in his shirtsleeves.
- Manjirō's name: nothing in the scene lets Elias know that Mung is not his name. He asks "Is that a Fairhaven name?", and Manjirō's answer gives it.

**Kept:** "Manjirō looked at the coins". The "money" rule (r2) covers what the Mines office pays out. The purse is Elias's own, and in 1850 it holds coin of any mint. The record note says so.

**Checks on r3:**
- outline: 0 errors.
- Elias: 8.2% of sentences over forty words, mean 18.6.
- No four-word repeats.
- Walk-on caps: 0.
- Canon lint clean.

The reading copy (r2 doc) is edited to match.

### Chapter 22, r3 → r4: the author's edits and a new joke (20 December 2026, 10:33)

**The author's doc edits, synced:**
- "Hush," she said. "You'll..." The line breaks off before "Father", and her voice trails off.
- "Eli" and "Abigail" are cut, so the turned-down wick carries the turn alone.
- Sister Lusk's "after dark" is cut.

**The joke, rewritten at his asking for a funnier one:**
- Was: "Don't. It was a poor job. I'd do it better now."
- Now: "Don't." … "It was a good job when I gave it back. You never did wipe your thumbs."
- It is mock-gravity with the joke on herself: a straight-faced claim for stitches the reader has just seen are uneven and too big. The blame then goes onto him.
- It calls back her first line in the book (1.1.1, "Eli, wipe the grease off your thumbs before you touch it again"), which Elias remembers two beats earlier. The Director is the boy at her father's table again.
- The voice sheet's sample line (abigail.md §5) is updated to match.

**The author's own joke, synced (10:52):**
- He replaced the thumbs line with: "I only sewed it so the pages would stop blowing into my soup. I didn't want French in my dumplings."
- It stands on canon: the Plutarch is the Colonel's Dacier, in French (1.1.1).
- The thumbs stay in Elias's memory just before it.
- The voice sheet's sample line now carries his line.

**POV:** he took the fix for "as she realized" ("Her voice trailed off, and she sat still with what she had almost said").

**Inventions:** "Abigail" in answer at the watch night no longer stands.

**Checks on r4:**
- outline: 0 errors.
- Elias: 8.3% of sentences over forty words, mean 18.7.
- No four-word repeats.
- Walk-on caps: 0.
- Canon lint clean.

**The author's last edit (11:06), synced:**
- He stands too, by the hearth, "meaning to go".
- She is turning the wick down when he crosses to her and puts his hand over hers on the lamp, "so that the flame stayed low and did not go out".
- The turn is Elias's move, and it is still unspoken.

**Chapter 22 passes G3** at r4 (author, 20 December 2026, 11:06: "I think the chapter is good now"). The reading copy is renamed "(r4)" and matches the repo.

## 20 December 2026, Stage 4, chapter 23 (The Letter)

The author: "I think the chapter is good now. You can proceed to chapter 23." (11:06).

**Drafting packet additions** (PROCEDURE.md, Stage 4, item 1):
- **First appearances:**
  - *Pablo de la Guerra* on the page in a POV scene: glossed once as the long, grave man from Santa Barbara who had been to Washington for the Republic (14-queretaro.md has him sign there).
  - *Tumu's brother, the headman*: a walk-on who nods the interpreter on, unnamed.
  - *The waterman*: a walk-on with a tap on the back of his tank (research §2, the watermen until 1854).
- **Reminders:**
  - *Tumu's condition of 1847* (`13-the-bar.md`): "No camp in it, no ditch to carry the water off, no road, unless the council said"; "so there are two men who heard it"; the near mule; the net of fine cord; his slow mission Spanish.
  - *Caleb's office* (chapter 21): license commissioner for the southern district since the spring.
  - *The rail* of chapter 19, still running uphill to the road.
  - *The button* she sewed in January (chapter 22); Sister Lusk; Rourke.
  - *Lot* (`18-the-window.md`): the ride of October 1849 and the gray that bucks.
- **Entry bridges:**
  - *the-leave*: Caleb has come up from the bars of his district, below the tract, to hear where the line will run.
  - *the-form*: the papers on the tent's table.
  - *the-letter*: the spring after the treaty, at the mission. The letter comes in Caleb's pouch, in the office's packet, so that "Caleb knows" (L366) is on the page.
- **Particulars:** the wet season and the grass coming green (research §2, marked [V], kept general); the watermen's carts; the American River bottoms above the flood line.
- **Departures from the stub:**
  - Tumu stops the reading with "*Otra vez*", not a hand flat on the clause. Hands on paper are on the author's list of overused images, and the line rhymes with his saying the condition twice at the bar.
  - The commissioners' teamsters are cut. Caleb stands "at the back, by the wagons", not "stood at the back", which keeps the font's echo free for chapter 24.

**Drafted r1:**
- `the-leave`: about 975 words against 1,050.
- `the-form`: about 295 against 250.
- `the-letter`: about 880 against 1,000.

**Checks on r1:**
- outline: 0 errors, the 3 expected warnings.
- Elias: 8.5% of sentences over forty words, mean 18.5.
- Caleb: 2.1% over forty, mean 13.7, 38.7% under eight, "which" 0.4 per 1,000, no Elias words.
- Chronicler (section): 14.8% over forty, mean 24.0, 7.4% under eight, no semicolons.
- No four-word repeats from chapter 23, and no cross-section echoes after variation: "he did not know", "looked at him a moment", "stood at the back", "end of the table", "did not raise his", "down the fort road" and "the way he had said" were all varied.
- Walk-on caps: 0.
- Canon lint clean.
- The archive is named once in the section, in `the-form`.

### Chapter 23, r1 → r2: Pass A and Pass B (20 December 2026)

**Pass A (canon and craft).** The treaty terms match L376 and the 1847 callbacks match chapter 13. It found two MUSTs in the Chronicler passage and two in the openers. All of the following were adopted:
- *the-form:*
  - It opened on "The papers on that table", but no paper gives the Chronicler the tent. It now opens on the sheet itself, "eighteen times over", and the archive is not named.
  - "An instrument that did what it was drawn to do" passed judgment on the form and is cut.
  - "Homeland" replaces "reserve", so the thing has one name.
  - The refusal's two reasons are given as the paper's own.
  - "The last of the seventeen", so the number cannot be misread.
- *Openers and scene-setting:*
  - The clock opener "since the rain stopped" is gone.
  - "He heard Caleb before he saw him" repeated chapter 21's opening move and is gone.
  - Caleb's walk up to the tent is now on the page.
  - Caleb's fire now opens its paragraph.
- *Caleb's view:* he stands behind the table, so he can see the pencil.
- *Walk-ons:* the interpreter gets a body (shirt buttoned to the throat), and the headman is "the heavier of the two".
- *The roads clause* is in Caleb's own words. "Caleb could find nothing wrong with that" lets Tumu catch what the witness missed.
- *Wording:*
  - "drew the copy to him";
  - "the shirtsleeves";
  - "his chair";
  - "Mr. Vance";
  - "I won't";
  - "bench", not "bottoms";
  - "could find", not "could have found", so the farm is live for a moment.
- *Cuts and changes:*
  - "Caleb said nothing else at all" is cut.
  - The police returns replace the district's.
  - The lover's look is added: the knot at the back of her neck coming down with the work.
  - The last image is her looking at the coat, not at his hand, so no hand lies over a paper.

**Pass B (blind reader): adopted.**
- The first paragraph anchors Caleb, and "In goods" gives "never in spirits" its meaning.
- The Cosumnes tract is glossed once by the Chronicler, with its 190 square miles, which explains the dateline.
- The volunteer companies are glossed: the mining counties asked the Republic to pay for them.
- De la Guerra is the Republic's commissioner for this treaty, and has been to Washington for it (14-queretaro.md).
- "Prince Lot". Elias does not know the hand until he reads the letter.
- Who promised is now plain. At the fire Caleb says "He said yes to it", and in the tent "You said yes to it, at the bar".
- The police offer is tied to Sonora and Vallejo: "no miners' meeting can call it out".
- "Caleb was slow with paper" (its third use) and the near mule are cut, since one scene had too many lifts from chapter 13.
- "Came by the back way after dark" replaces the refrain of chapter 22.
- She wipes her forehead on her shoulder, since the strand pushed back with the wrist was chapter 19's gesture.
- Her father's chair is by the parlor window, and the boots are at the kitchen door.

**Kept against review:**
- "That's a soldier's stitch" beside chapter 22's "landlady's stitch". Her verdicts on stitches are the brief's line and her way of reading men.
- "Farming lands" on the handbill. The farm stays unsaid by anyone.
- The gray that bucks, the section's one licensed horse, in Lot's letter (Q13's "come and see the islands and ride").
- Sister Lusk in the boots line. Pass A offered a verse instead, but the Lusk line is the funnier.
- "Eli" in the scolding is not added. The author cut it at the turn.

**Flagged, not changed:** the brief's cast table gives Tumu c. 1814 (37 in 1851), but locked chapter 13 makes him "past forty" in 1847. The prose follows the locked text ("gray in his hair now"). The table, and the registry if it carries the year, want c. 1805 or earlier, by a CR at the lock (CR-108-R8).

**Inventions later chapters must honor:**
- Caleb told Elias Tumu's condition the same night in 1847, and Elias said yes to it. The omission from the form is therefore knowing, and the Mokelumne line is a promise kept when he is held to it.
- De la Guerra is the commissioner for the Upper Mokelumne.
- The police order is Vallejo's, after Sonora. Caleb has sergeants by May 1851, and makes his fire apart, by water.
- Caleb sews his own sleeve in big square stitches with black thread.
- The mission:
  - the beds dug in March;
  - the tub in the yard;
  - her father's chair by the parlor window;
  - the waterman's cart at the gate.
- She hums a Wesley tune and stops when she sees him (I-2's stopped hymn).
- The handbill: farming lands on the American River, above the flood, with water, on easy terms.
- Elias's imagined ground: the bench on the south bank, with loam over gravel and oaks.
- Lot is home by the spring of 1851 and writes a round, careful schoolroom hand. There is a gray at Honolulu that bucks, which 1.1.5 owes a ride.
- The letter is in the breast of his coat, behind her button.

**Checks on r2:**
- outline: 0 errors.
- Elias, Caleb and the Chronicler in band (the Chronicler at 14.8% over forty and 7.4% under eight).
- No four-word repeats or cross-section echoes from chapter 23 after variation.
- Walk-on caps: 0.
- Canon lint clean.
- Lengths: the-leave about 990, the-form about 295, the-letter about 865.

The reading copy is "Pacifica 1.1.4 · Chapter 23 · The Letter (r2)": https://claude.ai/artifact/7JjLxm1aYQqPcwNkaxUw3D (doc 33109252-2f96-480b-b861-d8dbef97f5a0, body 25f869d2-4fd2).

### Chapter 23, r2 → r3: the author's notes (20 December 2026, 11:49)

All four were adopted:
- **The candle.** A finger's width would take most of an hour. It is now "A drop of wax ran down the candle, and Elias waited". "The roads clause" replaces "the roads".
- **The-form's clauses.** The reader has just heard them in the-leave, so they are compressed into one sentence of "the same printed terms". "It carries one line more" stands as a sentence of its own, which keeps the Chronicler's bands at 14.8% over forty and 11% under eight. The passage is about 275 words.
- **The button.** The letter goes "into the breast pocket of his coat", and the button of January is no longer pointed at.
- **The boots.** She has his boots by the straps in her other hand, having tripped over them at the kitchen door, so they are where he puts them on.

**Checks on r3:**
- outline: 0 errors.
- Voices in band.
- No new echoes.
- Canon lint clean.

The reading copy is edited to match and renamed "(r3)".

### Chapter 23, r3 → r4: Elias meaning to do things (author, 20 December 2026, 12:15)

> "It's quite good, the only thing that tripped me up is a distinctly high density of elias meaning to do things."

**The letter scene:**
- "meaning to go through it" and "He meant to get to the pouch" are cut.
- "The pouch lay unopened in his lap" shows the same thing. It is "in his lap", not "on his knee", which would echo the treaty copy in the-leave.
- Chapter 22's "meaning to go" (the author's) stands.
- Her "If you mean to sleep in Father's chair" is her speech, not his intention, and stays.

**The author's doc edits, synced:**
- "giving every word its due", without "and hurrying none of them";
- "he heard his name called at the gate", without the voice Caleb uses for mules and for him;
- "It still ran uphill to the road" is cut.

**Checks on r4:**
- outline: 0 errors.
- Voices in band.
- No new echoes.

The reading copy matches and is renamed "(r4)".

### Chapter 23, r4 → r5: the author's three lines (20 December 2026, 12:23)

All three were adopted as written:
- **The pen.** "Elias blotted it, laid the sheet aside, and wiped the pen." Beside the blank copies, it shows he is done writing, and nothing says so.
- **The house.** "oaks enough to shade a house", and "he thought he could run the lines in an afternoon". For a half-second he sees a house, not only a survey. The farm is still never said.
- **The letter.** "He would have been hard put to say what to call it, if she had asked" is cut, and the letter goes into the pocket and "said nothing about it" in one sentence. "She did not ask" now answers his silence, not his thought.

**Checks on r5:**
- outline: 0 errors.
- Voices in band.
- No new echoes.

The reading copy matches and is renamed "(r5)".

### Chapter 23 passes G3 (author, 20 December 2026, 12:26)

> "Ok chapter 23 is good. You can proceed to draft ch 24"

Chapter 23 stands at r5. The reading copy matches the repo.

## 20 December 2026, Stage 4, chapter 24 (The Oath)

**Drafting packet additions** (PROCEDURE.md, Stage 4, item 1):
- **First appearances:**
  - *Marcus Vance*, through his brother's eyes. Caleb knows him by his shoulders. He was a lieutenant in the American army, fought for the Union in Mexico and so has no service to count, resigned when Caleb wrote (16-sutters-fort.md has the letter), landed in April and waited his time. He is to drill the police that summer.
  - *The circuit judge* on a wagon bed.
  - *Purdy of Bidwell's Bar* and his mother's ring.
  - *A Cornishman from the Mokelumne.*
  - *A teamster* who leads Caleb through the reel.
  - *The ship's boatman.*
- **Reminders:**
  - *Halvor Lunde* (chapter 19), glossed as the hulk's ship-keeper whose name was first on the flood's list.
  - *The knoll's bet* and the roofs (chapter 19).
  - *El Ensayador* (chapter 18).
  - *Caleb dancing at Monterey* in 1845 (09-sonoma.md).
  - *Caleb at the back at San Carlos* (09-sonoma.md).
  - *Kohler and his stone* (chapter 18).
  - *The handbill and the boots* (chapter 23).
  - *The gate by the crooked rail.*
  - *The Plutarch's stitches.*
  - *Prince Lot's letter.*
- **Entry bridges:**
  - *the-court*: Caleb at the back of the square.
  - *who-rode-ahead*: the next morning's papers.
  - *the-levee*: the night, on the crown of the new levee (research §2).
  - *the-walk-home*: midnight, the mission's women gone ahead for the Sabbath (R6).
  - *the-sailing*: down by the river boat the night before (R7). The ship is unnamed.
- **Choices:**
  - *The font's echo* is carried by another gesture, as the brief asked. Caleb, the Republic's since Olompali, finds his right hand half up with the front rank's and puts it in his pocket ("He held with this").
  - *No lanterns* (the author's list): the fires on the levee and the boats' lights instead.
  - *The figures:* "two years" only in Elias's mouth; "twenty-seven" is canon's.
  - *`lycurgus-oath`* pays off by structure: the oath is sworn, and he goes, with the Plutarch handed up at the rail.
  - *The pregnancy* is not hinted (I-2).

**Drafted r1:**
- `the-court`: about 860 words against 900.
- `who-rode-ahead`: about 190 against 200.
- `the-levee`: about 1,035 against 1,000.
- `the-walk-home`: about 410 against 500.
- `the-sailing`: about 480 against 400.

**Checks on r1:**
- outline: 0 errors, after the walk-on tags were re-cut.
- Elias, Caleb and the Chronicler in band, after splitting four long Caleb sentences and lengthening one of the Chronicler's.
- Section four-word repeats and cross-section echoes varied, sixteen in all.
- Walk-on caps: 0.
- Canon lint clean.

**Resume here (superseded):** chapter 24, Pass A and Pass B on r1.

### Chapter 24, r1 → r2: Pass A and Pass B (20 December)

The blind packet was built by hand, as PROCEDURE allows. `blind_packet.py` refuses above 60,000 words, and the text before chapter 24 is 60,632. Pass B had chapters 13–23 in full and a mechanical name index for chapters 1–12 (from `split_reader_edition`). Pass A had the usual packet. Pass B's three main points were checked against the locked text before anything was changed.

**Adopted (canon).**
- *The license* (Pass B; 17-the-coupon.md): a citizen pays the royalty and no license fee. The speech is now "You've taken on the license … Not to pay it. To see it paid by the men behind you, and fair to them. You'll pay the royalty as long as you dig, and the coupon to London comes out of the royalty until the Republic owes nobody."
- *Caleb's oath* (Pass B; 17-the-coupon.md): "He had sworn his own on the Fourth of July in 'forty-six."
- *Marcus* (Pass A MUST, Pass B): "His younger brother Marcus"; West Point; "the war bought him nothing at the recorders' tables" replaces "no service to count", which used one of Elias's words in Caleb's voice; he came by Panama, since the letter went in October 1848 (16-sutters-fort.md) and the Horn could not have landed him by April.
- *Kohler's window* (Pass A, Pass B; 18-the-window.md): it stays on Clay Street, San Francisco. "Take it to the window on Clay Street when you're next at the bay."
- *The Assayer* (Pass B): the first time in English and to his face, after "El Ensayador" at the window in chapter 18. He weighs the ring in his hand; the clause about weighing dust "before there were scales" is cut, since he has carried a brass scale since chapter 13.
- *The roofs* (Pass B): the hotel's upper window now matches chapter 19, with the woman's shoes and the man's clock.
- *Lunde* (Pass B): his English is "picked up since the water went down", because chapter 19 gave him nothing but oaths.
- *The levee* (Pass B): "the dance on the new levee along Front Street", since the reader has seen only the bank.
- *The papers* (Pass A): 31 May 1851 was a Saturday, so the papers are re-dated to Monday 2 June in the record's cites, chronicler.toml and research.md. The prose says "when they next came out".

**Adopted (craft).**
- *Figures.* "every half year" is cut from the court, so "two years" is its one figure. In the sailing, "the thirtieth of June" is the only figure: one fair copy and another, with "Two of his men" and "It was the first week of June" cut.
- *Abigail.* "the plainest woman on the levee" read as a verdict on her looks, against the 18 December note. It is now "the plainest-dressed woman on the levee and the one he watched", and "plain" no longer appears five times. One side of her mouth goes a beat ahead of her face at the table (the brief's tell). On the walk home her face is grave under the lamp and that side does not move.
- *The pregnancy.* "which was quick for so short a walk" is cut, since a reader coming back from I-2 would take it for a sign.
- *The crowd* (never orderly). The last class of the day; the square filled to the stores' roofs; a man on a dray bawling for the judge to speak up and being hushed louder than the judge; "by the look of it" for the crowd's own idea.
- *Hands on paper.* Elias is bent over a roll while a recorder reads names off it.
- *Horses.* "a bull-and-bear fight" replaces "a horse race".
- *Openers.* "Later, every party found a use for one" replaces "A year later". The fires hang on the set ("The set ran along the crown of the levee"). The last paragraph hangs on the cups. The sailing's opener no longer has the levee's shape and is anchored on Caleb.
- *Names.* The Cornishman is Penberthy.
- *Elias as company* (CR-111 H-24): "He did the next turn with his elbows clapped to his sides like a recruit's, and the set cheered him for it."
- *Names go, particulars stay* is shown, not stated. The cooper's man asks for his name and is told the ridgepole again. "He had his voice this time." "Nobody … would have taken the other side" is cut.
- *Overexplaining.* Cut: "plainly, in pieces"; "said neither"; "She had never in her life said a thing twice"; "as if she had not known what else to do with them"; "without looking back".
- *Geography.* Front Street runs along the levee, so "a long way off" is cut, and the walk crosses the town ("up through the town and out along the fort road").
- *The sailing.* "Prince Lot had asked him for the summer, and Elias had leave from the office until the autumn": a visit, not flight, with the reason still unsaid. "He knew how things stood at the mission", since Caleb saw the spring and not the winter. "Miss Merritt's water … read him by it." "'Not the clerk,' Elias said again." "holding the book clear of the wet" (chapter 23 cut "on his knee"). "A man at the rail."
- *The Chronicler.* "the fifth anniversary"; "the thousands of it"; "until the Director came up" (the pronoun had nothing to refer to); the handbill's real charge, "called that word a claque's"; "when by then the credit was worth having" marks the reading as his.
- *Caleb's band.* Long sentences split; "as if" and "which" thinned.
- *Walk-ons.* Purdy is gaunt, in a shirt with the store's creases; the boatman shifts his quid; Lunde's sentence is split.

**Declined or deferred.**
- *Kohler is named* (Pass A 1.5). Brief §4's "Kohler and Broderick (not named …)" is read as C3's list of candidates for the rider. Kohler's two mentions are callbacks: the stone, and "Not the clerk". This is flagged to the author.
- *The language of the oath* (Pass A 1.8). English stays implied; the Chilean swears in Spanish and nobody minds. Logged as an invention.
- *"a man of twenty-seven"* stays: it is canon's own wording.
- *"a half second"* stays (the brief's Q16).

**Inventions to honor later.** The oath is read clause by clause to the last class of the day from a wagon bed, with Vallejo on a platform and the recorders' tables at the side. One of Elias's sentences is lost under a cough. Elias's words, as quoted in the court. The camps' handkerchief custom; Lunde ties it ("Now you are a lady. Somebody has to be."). Penberthy of the Mokelumne. Purdy of Bidwell's Bar and his mother's ring, for the Clay Street window. The tannery, the cooper's and the hotel roofs. Pruett has no first paper and is "for home this summer". Abigail's words on the walk home, which I-2 must quote as written; she asks *on the walk home from* the levee, so the voice sheet's I-2 register line "on the levee" must change at I-2's drafting. The Plutarch goes to Honolulu by hand. The instruction to Kohler (accounts close 30 June; fair copies for the Treasury and the bondholders' agent; Kohler signs every sheet, not the clerk).

**For CR-108-R8 at the lock.**
- L379's "hat in hand" becomes the hand half raised and put in a pocket.
- L382's "an hour after thousands have called his name" becomes "the night thousands have called his name"; the record's turn is already changed.
- Brief §4's off-page line on Kohler, if the author agrees.

**Records.** The present lists add a man on a dray (wants the judge louder), Penberthy the Cornishman, the men with things to weigh, and the boatman (shifts his quid). Each tag was checked against the register. The levee's build says "across the coals". The walk home's build says "lamp", not "lantern". who-rode-ahead's turn reads "claims, accuses or disowns". Each record has an r2 note.

**Lengths (target):**

| Scene | Words | Target |
|---|---|---|
| the-court | 932 | 900 |
| who-rode-ahead | 198 | 200 |
| the-levee | 1,122 | 1,000 |
| the-walk-home | 389 | 500 |
| the-sailing | 468 | 400 |

All are inside ±20%.

**Checks.**
- outline: 0 errors and the 3 expected warnings.
- voice: every band in, for the section aggregate.
- Walk-on caps: 0.
- Canon lint clean.
- No cross-section echoes in chapter 24.

Reading copy (r2): https://claude.ai/artifact/2nh3jQkadaRjTgNtDid7Y7 (doc 0e7a49c7-dbe9-4e67-9865-2dc0ac7d3cd4).

**Resume here (superseded 13:24):** G3 on chapter 24 (r2).

### Chapter 24, r2 → r3: the author's notes (20 December, 13:24)

All five notes are adopted.
1. *The mouth's tell.* At the levee it is now "and the corner of her mouth went up", the tell as chapters 19 and 20 have it, without re-explaining it. Chapter 20 has a bare "went", so the phrase is not identical. "corner of her mouth" now appears three times in the section; that is deliberate, since it is her tell. The walk home stops on "The lamp was on her face, and it was grave." Of the two options the author gave, this one leaves the contrast to the reader.
2. *The boarder simile* is cut. It made her sound transactional at her bravest moment. The author's line is used: "Her fingers caught once at her skirt where her apron would have been, and then she let them fall." The folded arms go with the simile, and "Marry me" follows directly.
3. *Elias speaks.* "The Republic isn't out of—" replaces "He began on the Republic. She did not let him get far." It is five words, broken off before it can become an answer, so the unsaid line (his answer) is kept. The em dash inside the quotes follows chapter 19's "and then—".
4. *Two cleanups.* "Each part of the crowd seemed to have thought of it alone", which is the section's only "seemed" and well inside Caleb's band. "He went down and back" has no object: "down the line" would have been a cross-section echo (1.1.1 the-slope, 1.1.3 sutters-fort), and "down the set" would repeat "The set" from the sentence before.

**Checks.** outline OK (0 errors, 3 expected warnings); voice bands all in; no cross-section echoes in chapter 24; walk-on caps 0; canon lint clean. The reading copy is updated in place and renamed r3: https://claude.ai/artifact/2nh3jQkadaRjTgNtDid7Y7

**Resume here (superseded 21:27):** G3 on chapter 24 (r3).

### Chapter 24, r3 → r5: the author's own revision (20 December, 21:21 and 21:27)

The author pushed r4 and r5 to the branch himself.
- **r4.** The court and the ownership speech are tightened ("Nobody gave you a country today … this Republic answers to nobody", and the election warning). The levee is made dignified: Elias doesn't clown, hands the handkerchief on, and stands openly at her shoulder. The walk home is rebuilt: the back way, Sister Lusk and Father's books, the front door, the bread pan, and "I'm only going to say it once". who-rode-ahead opens on the question of whether the crowd gathered by itself.
- **r5.** In the sailing, the crossing at the bow rail, a single instruction, and Elias standing in the bow toward the heads.

The records and notes were not updated at r4 or r5; that was done at r6.

**The review (21:39).** I flagged:
- the walk home against L382 and Abigail's sheet (an ask by hints, the Republic gone, the bread pan settling chapter 23);
- the levee against chapter 9's Monterey dance (Taos elbows);
- the Chronicler's new first sentence (a drawer-label opener; "over the President's");
- in the court, the San Carlos font, the lost nouns and the doubled "as if … inspect";
- the speech's "for their votes" and "Don't sell it cheap";
- three nods;
- three small items;
- Elias's band, down to 7.9% of sentences over 40 words.

### Chapter 24, r5 → r6: the author's decisions (20 December, 23:18)

- **The walk home.** She asks plainly enough as it stands. "Give it up, Eli" is too offensive and shuts the talk down, and "Marry me" in the middle of the scene deflates the rest.
  - The direct bread-pan exchange is cut. The hint comes on the way home instead: under the last lamp, a land agent's bills for American River lots, which she passes without turning her head.
  - The Republic goes back in, after her ask: "The Republic isn't out of—" / "I didn't ask you about the Republic."
  - "I'm only going to say it once, Eli" stays.
- **The levee.** His elbows have never come in since Taos, "whatever the captain at Monterey had done with them". Nothing else from r4 is reverted. The three small items are fixed:
  - "no window to stand back from" (chapter 22);
  - "the town he had helped to make" cut;
  - "the talk went on behind them", since "men from the boats" was three times.
  Caleb almost fails to keep a straight face: "for the length of a turn it was a near thing, but he got his face back in order and danced on". This replaces the nod, and the r3 back turned, which was too cold for the moment.
- **The Chronicler.** The first sentence stays.
- **The court.** "as he had at San Carlos with Elias at the font" (the reader knows Caleb did not kneel); "said the words"; "his own oath"; "as if for inspection" cut; "so the new men will vote for them. Don't."

**Mine, for the band.**
- Elias's share of sentences over 40 words was 7.7%. The elbows sentence carries the captain clause.
- At the gate, two sentences are merged ("which she had not done since the levee"). This also varies a cross-section echo, "for the first time".
- "Stood at the back" is kept as a deliberate echo of 1.1.2's the-font.

**Records.**
- The walk home's synopsis, build and reveals are rewritten.
- The levee's synopsis, the sailing's synopsis and turn, and every record's note are updated.
- The teamster is gone from the levee's present list.
- Abigail's voice sheet now carries the walk-home lines as written. The I-2 register test ("I asked him on the levee for the whole of him") is left for I-2's drafting.
- For CR-108-R8 at the lock: brief §4's "I won't ask you twice" is now "I'm only going to say it once, Eli"; the record's "plainly and in pieces" is now "plainly enough".

**Inventions to honor later (r4–r6).**
- Elias's speech as it now stands: "Nobody gave you a country today …", "this Republic answers to nobody", and "Before the next election men will come round your camps asking you to cut the two years short so the new men will vote for them. Don't."
- The land agent's bills on a Front Street shutter.
- Abigail's walk-home lines, which I-2 must quote as written.
- Elias stands openly at her shoulder at the levee, where the town can see.

**Checks.** outline OK (0 errors and the 3 expected warnings); voice bands all in; walk-on caps 0; canon lint clean; the one cross-section echo is the deliberate "stood at the back".

**Resume here (superseded 21 Dec 08:29):** G3 on chapter 24 (r6).

### G3: chapter 24 passed (21 December, 08:29)

The author: "I'd say we're ready for stage 5." Chapter 24 passes at r6, and with it all six chapters (19 to 24) have passed G3.

## Stage 5: checks and review (21 December 2026, from 08:29)

**Scripts.**
- `outline.py check`: 0 errors and the 3 expected warnings (31 May 1851 in several places).
- `voice_check.py`: every band in. Elias: 505 sentences, 9,360 words. Caleb: 259 sentences, 3,882 words. Chronicler: 36 sentences, 840 words.
- `lint_canon.py` and `lint_walkons.py --section 1.1.4` are clean: 0 over the caps. The only build word in the section is "gaunt", once.
- `chronicler.py catalog` reported the papers of 1851 as cited by no scene, because the cites line had been re-dated at r2. The finding aid's entry (`sacramento-papers-june-1851`) now carries the aliases "the Sacramento papers of 2 June 1851" and "the papers of 2 June", the date 1851-06-02, and the credibility line "printed on the Monday (1 June 1851 was a Sunday)". It maps again.
- The hygiene pass (`lint_prose.py`) is never a gate. It finds three banned narration adverbs, which go on the fix list: ch21 "It let them through slowly", ch21 "he said quietly", ch24 "The noise went down slowly". It also finds no narration dashes.

**Cross-section tics** (`prose_audit.py tics`, 62,975 words in 85 scenes).
- The watch words are at or near zero in 1.1.4.
- The only four-word phrase 1.1.4 adds across sections is "stood at the back", the deliberate echo of 1.1.2's the-font.
- No new formula goes into `tics.toml`.

**Reviews in fresh contexts.** The packets were in /home/claude/s5, with no drafting notes and no build lines:
- Pass A over the whole section, with the records and the author's binding decisions;
- Pass B, the blind reader: 1.1.3 in full, a name index for chapters 1 to 12, then chapters 19 to 24 as one section;
- a fact audit against research.md, canon and the earlier text, with web checks;
- the Chronicler referee, with the cards, the finding aid and `chronicler.py audit`.

No reviewer found a canon break in the POV prose. The two reviews' MUST items are in the Chronicler passages and the walk home's opener.

**Applied (one consolidated list; each scene's record carries a "Stage 5 (21 Dec)" note).**
- *Canon and facts:*
  - the-summer has "vested titles" (L363) and its finding-aid entry matches.
  - The accession men's own charge (L356), read for what they quote.
  - "nobody offered him the chair again" is cut from the 1850 letter, which could not know it.
  - de la Guerra went "to Washington for the Republic" (ch 13).
  - "its term out with the old year" is cut (L309: six months).
  - Vallejo signed "as soon as he came in" (inaugurated in the autumn).
  - The river boat's hour: an 1850 *Sacramento Transcript* item (4 May 1850) has the down boat boarding at two in the afternoon, with supper aboard before San Francisco. So: ch 20 "as it came in … by the next night"; ch 22 "into the bay by the next evening"; ch 24 "on the San Francisco boat the day before".
  - "bullwhip" (first recorded 1852) becomes "a teamster's whip".
  - "a Wesley hymn"; "the Mexican War".
- *The unsaid:*
  - "a chain and a man" (a returning reader would see the child in "a boy").
  - The recorders' circular covers the districts' mounted police, so the omission no longer points at Caleb's men.
  - "nobody offered him the chair again" also spoiled the calling in May.
- *The Chronicler:*
  - who-rode-ahead keeps the author's first sentence, with the waiver on the card. "his name, which it called in English and in Spanish" replaces "the two names", which read as the Director's and the President's after it. The false puzzle "happened to be in town on the same Saturday" goes (the men were in town to swear), as do "Later, every party found a use for one" and the plural fire companies.
  - the-form: "the Director" throughout; its third paragraph opens on the government that sent the form; the counties' reason; "Native".
  - the-summer: the sheriff "says less"; Pico was leaving the presidency; "Whatever grievance he had"; the register "opens and confirms"; the Land Fund glossed.
  - Two quotations are catalogued: the treaty's line and Pico's sentence. The finding aid is amended for the riot return, the recorders, the papers, the handbill, Pico and the refusal.
- *The rules:*
  - the-walk-home opened on its entry bridge. It now opens on the land agent's bills, and the women going ahead is its second sentence.
  - "By noon" becomes "The boat had in it now".
  - The levee's "Later," becomes "When the fires had burned down".
- *Clarity and reminders:*
  - godfather Alvarado's; Pruett "who had been with him on the Jornada"; Pablo de la Guerra; Sister Lusk "from the congregation"; Stockton "the landing on the San Joaquin".
  - "after Elias's voice"; "the steersman took the board"; Pruett's appositive; "That night Caleb made his fire".
- *Echoes:*
  - Sutter's dinner simile.
  - "half knew" (the grave).
  - Two habit formulas.
  - Castro's sword off his knees.
  - The thread's close without the coat (three chapters closed on his coat).
  - Lunde's untranslated line and the men's laugh ("swore at him in Norwegian, as he had in the boat").
  - "He had never taken out his first paper" (told in ch 20).
  - The sailing's recap of ch 23, cut to the water at the gate.
  - "laid the difference" (a watch word).
  - "worked Lunde's knot loose".
- *Records:*
  - the-grave's turn and synopsis (she gives him the water and the fence and keeps the wish); the-committee's synopsis notes L356's reason left implicit; the-form's "no Caleb" cut; the-meeting, the-stove and the-summer synopses; the-meeting's walk-on tag; the sailing's mentioned line.
  - Drafts bumped: ch 19 r9, 20 r5, 21 r9, 22 r5, 23 r6, 24 r7.
- *Band:* Elias's share of sentences over 40 words fell to 7.7% after the cuts. "nobody was allowed to stand out of it, not even the Director" and one walk-home sentence are merged. The Chronicler's 17.1% over forty is brought back by splitting the Occupancy Act's sentence. All bands are in.
- *Brief and voice:* the brief's cast table gives Tumu "before 1807" (locked ch 13: "past forty" in 1847). The voice sheet's I-2 register line now reads "on the way home from the levee".

**Not taken, with reasons.**
- "the corner of her mouth", "They meant it tonight", "Elbows in, Eli" unattributed, her "Mr. Vance": the author's decisions.
- Pass B's "the House": not in the prose; the records' "House" is left.
- The chairs rocking three times: setup, use and payoff in one scene.
- Caleb seeing the flood stain: the tailboard shows it.
- The deathbed fence: it squares with Abigail's papers as her coded version, which is the design.
- Prince Lot's gloss: his letter reminds the reader.
- ch 22's POV anchor in the fourth paragraph: three short lines of dialogue, approved at G3.
- "the one pressed thing in Sacramento": the walk-on's joke, a different sense from ch 19's "one thing".
- Restoring L356's reason in the prose (Pass A option A): ch 20 left it implicit at G3, and the record now says so.
- The Chronicler's papers in play: the sheriff's return and the member's letter are read on the page. Moving them into `docs` puts the-summer over its paper budget, so it is a G4 item.

**To the author on the G4 sheet.** The canon amendment CR-108-R8; the walk home's new opener; who-rode-ahead's second and fourth sentences; the chair; the ending (whether Elias is seen to choose to go); who keeps the office while he is away; "the gate stayed shut"; "the moon and the two stars"; "Ma's peaches won't pick themselves"; Elias's office and the purse; the paper budget.

**G4 doc (21 December, about 09:20):** [Pacifica 1.1.4 · The Flood, the Oath, and the Water · G4](https://claude.ai/artifact/DYMWxTeBfWTsEw9YvbZo9b) (doc id 658e5d51-6c86-4d5b-adc3-3adf07047f6a). Four tabs:
- **Reader edition:** imported from `outline.py render --edition reader --section 1.1.4` at `d4496d1`, with chapter titles, and scene breaks as "* * *" paragraphs.
- **Decisions:** the G4 sheet, 13 items. Items 1 to 3 must be settled before the lock: CR-108-R8 as listed; the walk home's new first sentence; who-rode-ahead around the author's first sentence.
- **Scene records:** without notes and build lines.
- **Chronicler alone:** `chronicler.py thread 1.1.4`.

**Resume here (superseded 21 Dec 09:32):** G4.

## G4 decisions (author, 21 December 2026, 09:32)

- **1. Canon amendment CR-108-R8:** accepted as listed. It covers L382, L379, L350, L345, L266, Tumu's birth, the brief's §4 line, the papers of 2 June, and the inventions list.
- **2. The walk home's first sentence:** the author's own wording, edited in the G4 doc and pulled into the repo:
  > Under the last lamp on Front Street a land agent had pasted his bills along a shutter, lots on the American River, and Abigail went by them without turning her head. The other women had gone on ahead with the baskets and the cloths, for the Sabbath, and Pruett with them carrying the boiler. Past the lamp the town fell dark ahead of them, and behind them the fiddlers were still going on the levee.
  The record's build line now says so.
- **3. who-rode-ahead:** all five changes around the first sentence accepted.
- **4. The chair:** the cut stands.
- **5. The accession men's charge:** accepted.
- **6. The ending:** (a), left as it is; why he goes stays unsaid.
- **7. The office in the summer:** left.
- **8. The purse:** the gloss is added in the-summer: "must not also hold the purse, which the mines' royalty had become".
- **9. "and neither of them opened it":** left.
- **10.** "by the moon and a star" and "He did not tell her about the moon and a star" (chapter 22).
- **11.** "Ma's peaches won't pick themselves" is cut; Pruett ends at "When I've sold the wagons."
- **12.** The-summer's paper budget is waived on the card: five papers, with the sheriff's return and the member's letter moved into `docs`.
- **13. The lock:** waits on the author's word.

**Band.** The author's opening splits the long sentence that carried Elias's share of sentences over 40 words. To keep the share in band, one sentence of the knoll (ch 19) is joined: "…by his name on the tailboards, and then he pushed off and went back for more." All bands are in, and every check is clean.

The G4 doc carries every change: the reader edition, the Chronicler tab's gloss, and a "Decided" line on the sheet.

**Resume here (superseded 21 Dec 09:39):** on the author's word, the lock: `locked` in chapters 19 to 24, CR-108-R8 filed and integrated, and the log here.

## Lock (21 December 2026)

- **Author, 09:39:** "Yes please", to "Should I lock chapters 19–24 now and file and integrate CR-108-R8?" (G4 item 13).
- **Locked:**
  - the six chapters (19 to 24) at their G4 text, with `locked = 2026-12-21`;
  - every scene `status: locked`: 20 scenes, 14,052 words (Elias 66%, Caleb 28%, the Chronicler 6%).
  - The reader edition renders unchanged by the lock and agrees paragraph for paragraph with the G4 doc's reader edition (rev 9); only the doc's headings and one typographic ellipsis differ.
- **CR-108-R8 filed and integrated** (`2cfeb37`), from `CR-TEMPLATE.md`, `preflight.py --draft` clean:
  - L345 ("when he was thirteen"), L350 (Pruett's skiff and the knoll before the stove, the misses in silver), L379 (Caleb's hand, the reel, standing at her shoulder), L382 (the walk home in her own terms) and L433 (the fare) revised; hidden notes for the section's particulars in L266, L356, L359, L366, L376, L379 and L382.
  - Tumu born about 1805 (`cr_facts.py apply`; one fact change); a note on Tumu in the registry and the character bible.
  - The register entry carries the G4 word (09:32) and the lock (09:39); the historical background gains the section's anchors.
  - In checking the CR against the prose, two of the G4 sheet's shorthand items were corrected to what the page says: Pruett's wagons are not shown recovered (he says they will fetch up downriver), and the night of the flood was wet (it had rained since Tuesday; the water had gone down after New Year's).
  - `preflight.py --integration`: 9 of 9. AGENTS.md gains the CR-108-R8 entry and 1.1.4 in the manuscript paragraph.
- **The Chronicler's papers are canon from the lock** (PROCEDURE.md, Stage 6, item 3). The fourteen papers the three Chronicler scenes cite (the-summer, the-form, who-rode-ahead), and their printed wording, change only by amendment: the accession men's pamphlet of 1850, the Occupancy Act, Pico's letter, the Assembly's journal, the sheriff's riot return, the member's letter, Vallejo's later papers, the Treaty of the Upper Mokelumne, the commissioners' returns of 1851, the refusal of the volunteer companies, the Sacramento papers of 2 June 1851, the fire company's claim, the accession men's handbill of 1852 and the recorders' denial of 1852. Their entries are in `manuscript/archive/finding_aid.toml`; catalog: 94 of 94 `cites` clauses name a paper or a silence.
- **Waived at G4:** the-summer's paper budget (item 12). Kept by the author earlier: who-rode-ahead's first sentence (20 Dec 23:18).
- **Checks at the lock:** `outline.py check` 0 errors (the 3 expected warnings for 31 May 1851); all three voices in band; canon lint clean; walk-ons over the caps 0.
- **Handed on:**
  - to I-2 (Abigail, Sacramento, summer 1851): she quotes her own words of the walk home as written ("I'm only going to say it once, Eli"; not the brief's old "I won't ask you twice"); Pruett's last page is the levee and the boiler; the child, the marriage in August and Texas are hers to tell (L382);
  - to 1.1.5: the amendment becomes `CR-108-R10` (`CR-108-R9` went to chapter 18's relock, 21 December 2026); the Treaty of Monterey and the underweight coin open it (G1 Q8); the open threads `occupancy-instalments` (1852), `manjiros-passage` (the Satsuma channel and Hisa), `lot-friendship` (Honolulu), and later `charge-afterlife` and `the-assayer` (1856) and `mounted-police` (from 1854). Elias sails for Honolulu in June 1851 with leave until the autumn.

**Resume here:** I-2 and section 1.1.5 start at Stage 1 (brief → G1).


## Change after the lock: the Chronicler pass (author, 25 December 2026, 04:41)

The Chronicler passages of chapter 21 (`the-summer`) are rewritten and approved. No other scene changes, and `locked` keeps its date. The scene records carry the new `build` and `cites`; the new in-world wording is in the finding aid. What later sections must honor waits for `CR-108-R11` (`outputs/sessions/20261224-chronicler-pass/plan.md`).


## Change after the lock: the Chronicler, 25 December 2026

The Chronicler passages of chapter 21 (`the-summer`), told again as one errand and approved at 05:29 with the author's edits. `locked` keeps its date; the scene records, the finding aid and `style/chronicler_pairs.md` carry the change. Invented details are listed in `outputs/sessions/20261225-chronicler-17-18-21/results.md` and wait for `CR-108-R11` where later sections must honor them.


## Change after the lock: the Chronicler, 25 December 2026, 05:47

`who-rode-ahead` (chapter 24) is told again. `the-riders-1851` stays open. `locked` keeps its date.
