# I-2 Abigail Merritt, Sacramento, summer 1851: notes

Decisions, waivers, review rounds and the lock log for this interchapter (`manuscript/PROCEDURE.md`, scaled as for I-1).

## Stage 1 (21 December 2026)

- **Asked** (author, 12:26): "Please start with the brief for I2", the next step named at 1.1.4's lock ("Resume here: I-2 and section 1.1.5 start at Stage 1").
- **Read for it:** L195, L197, L345, L348, L366, L382, L744, L1109, L1213, L1506; CR-022, CR-105, CR-107 (rule 3, Layer 3), CR-109; `character_bible.md` (CT-PASTOR-DAUGHTER, CT-HENRY-PRUETT, CT-SILAS-CLAIMANT); `cast.toml` (no interchapter cap for Abigail: this is her only point of view); 1.1.1 `03-arkansas.md` (`merritts-room`, `deathbed`) and `05-jornada.md` (Pruett's peach trees, `pruett-watch`); 1.1.4's locked chapters 19–24, its brief (§4, Q11, Q19), research (R3, R5–R7) and lock handover; `style/voices/abigail.md` and `abigail.toml`; I-1's brief and notes (the pilot's form).
- **Found:**
  - CR-107 rule 3 keeps the deathbed wish unproved, and a first-person narrator would settle it: brief Q8 keeps it off the page.
  - Canon has religious liberty (L262) and no marriage law, and nothing on who held the mission's pulpit after November 1850: brief Q10.
  - Hannah Thorne's death, and why her letters never reached her son, are not in canon; Abigail holds the Thorne Bible and the letters (L197). Left off I-2's page and flagged for the 1863 brief (Q11).
  - Pruett has no birth year in canon (Q15).
  - The 1.1.4 handover named `CR-108-R10` for 1.1.5; if I-2 locks first it takes R10 (Q16).
- **Brief:** `brief.md`, sixteen open questions, the proposed record (§7), two new threads (`the-name`, `mission-school`); branch `manuscript/I-2-brief`.
- **G1 doc:** "Pacifica I-2 · G1 · Abigail Merritt, Sacramento, summer 1851", https://claude.ai/artifact/Wr4UdciLgd9nVBXGpdTFZf (project f1b29bb8-2280-477e-b7bc-ffcade0424ce, body 6a2907f9-bca2): the brief's open questions first, then the record, canon, voice, cast and Stage 3.

## G1 (21 December 2026)

- **13:13, the author:** three pushbacks and two sharpenings; "The rest of the questions are clear accepts." Recorded in `brief.md` §12:
  - Q4: the alternative. No goodbye after 31 May; she hears of the sailing as the town does and stays in the kitchen (keeps `the-sailing`'s "back up the river to that gate", L382, and 1838).
  - Q5: she tells Caleb because he will see her packing or hear the town's talk and would write to Honolulu; "I know he'd come back. That's why you're not going to tell him." / "Yes, ma'am."
  - Q10: the new preacher and his wife off the page, unnamed, two sentences; no marriage paper.
  - Q7: the shirt left on the nail in May, washed only now, on the day she clears the house.
  - Q6, Q11: `the-name` and `mission-school` one sentence each; `pruett-watch` optional; "the orchard" or "his mother's place", not "peach trees".
- `section.toml`: heading "Sacramento, August 1851" (Q13). The folder's slug still ends in 1850, from the skeleton; it is the unit's identity and stays unless the author renames it.

- **14:36, the author:** one addition at the very end, about 50 words: after her answer Henry goes out toward the front gate, tries the crooked rail and says he'll fetch a hammer and true it up for the new preacher before they go. The message gives the beat twice, once ending on her "Just leave it." and once on his words; brief §12 recommends his words, with no reply from her, for the author to confirm. The record's `build` now stops on the rail.

## Stage 3 (21 December 2026)

- **14:39, the author:** "Let's go forward with the research."
- `research.md`: F1, the child's calendar from quickening (quick in the second week of July, due early December); F2, the Panama sailings (*Tennessee*, 1 September 1851, recommended, with the wedding in the last week of August); F3, the new preacher appointed by the mission's superintendent, because the Oregon and California Mission Conference of 1848 covers only the United States. No pins. Nothing changes the approved brief. Open: her reply at the rail, and the wash day (Monday 11 August 1851, recommended).

## Stage 4 (21 December 2026)

- **14:44, the author:** "Let me decide once I've read the draft" (her reply at the rail). Drafted with the recommended close, his words; the alternative goes beside it in the reading copy.
- **r1** (`wash-day.md`, 1,207 words; `section.toml` gains `chapters`, `synopsis` and `turn`): opens on the hymn stopped at the tub; the shirt from the nail; the boat heard and the kitchen kept (1838 in one clause); the quickening at the hearth; no letter; the house and the pulpit in two sentences; Mr. Vance bound at the gate; Brother Pruett's two asks; Ruth argued with; "Yes, Henry"; the books and the name; the rail.
- **Checks:** `outline.py check` 0 errors; `voice_check.py` all bands (mean 18.0, 1.5% over 40, "and" 41.4, "which" 1.7); `lint_canon.py` clean; walk-on lint clean; tics: "told" thinned, "which" cut to two, "the last week of" (a cross-section phrase) replaced.
- **Citation fixed:** the mission school's licence revoked in 1906 is L1506, not L1281 (brief, record, notes).
- **Pass A and Pass B** sent to fresh-context reviewers. 1.1.4 runs past 60,000 words of text so far and `blind_packet.py` takes only chapter numbers, so the Pass B packet was built by hand as PROCEDURE.md asks above that size: chapters 19–24 in full and a name index for the rest.

- **Pass A** (canon and craft): three blocking (Pruett boarded before the flood, not since it, chapter 19; "this house" when she was eleven, the house of 1849; her naming her own trimming, against voice sheet §3), eight should-fix, nine to consider. **Pass B** (blind reader): no hard cold drops; the "he" after the boy at the fence and before "went down the walk"; the step from an emptying house to telling Caleb; where she meant to go before Pruett; "boarded since the flood"; "this house since I was eleven"; local echoes; too many maxims.
- **r2** (one list, 1,174 words): all three blocking; Caleb told the child, not "all of it", so only Pruett gets the whole; the step spelled out (he would ask where she was going, and Sister Lusk would know by September); "Where I would go after, I had not settled"; "Eli went down"; "I will not fetch him home by duty" for the balanced Republic line (Pass A: the verb touched the unsaid, and the line was canon explaining itself); the sleeve and summons maxims replaced ("I have trusted him since"; "the dinner bell brings the boarders"); Pruett's age shape cut, "eats slower" cut, his beat through the horn finger instead of the road (Pass A: the two men took the news alike); "He did not change a word of it."; the plans in order; "Henry went down the walk"; "Brother Pruett's mother"; "a freckled boy … on the rails" (Pass A: a walk-on wants a physical particular; chapter 19's fence is rails); "hung it out" (Pass A: "pegged" is British); "in 'thirty-eight" (his age in April 1838 is thirteen or fourteen on an approximate birth year); a new opening sentence, so it is no longer the voice sheet's sample.
- **Not taken, for the author:**
  - Pass B wanted "Henry Pruett" spelled out on his entrance. The reader has "Henry Pruett" from chapters 6 and 17, and the narration keeps "Brother Pruett" until her answer (Q7).
  - Pass B wanted "Silas" named. G1 Q11 keeps it "Father's name".
  - "That was true enough" repeats chapter 22's "true enough". It is the voice sheet's designed tell, constant 2.
  - Pass A asked whether "Henry's", in the name sentence, breaks "Henry once". G1 Q11 gives the sentence as "Father's name, and Henry's".
  - The shirt passage stays close to the voice sheet's register test, as G1 Q7 sanctioned.
- **Checks on r2:** `outline.py check` 0 errors; voice bands all inside (mean 17.8, "and" 44.3, "which" 1.7); walk-ons 0 over; canon lint clean.

- **Reading copy:** "Pacifica I-2 · Abigail Merritt, Sacramento, August 1851 (r2)", https://claude.ai/artifact/T6As3SWv9CkPxqeNGJNn7p (doc d34666f4-c968-4213-8e62-c3f1b389e657, body eb3173d3-54f6); a comment on the last line offers the alternative close, her "Just leave it."

## G3/G4 read (21 December 2026)

- **15:38, the author:** "i made some edits." Synced from the reading copy (rev 73) as **r3** (1,134 words):
  - the shirt is "a white linen shirt", and the boy asks "whose the white one was";
  - "meaning to take it home" and "That was true enough." are cut;
  - "a woman can miss more than once with the heat and with grieving";
  - "I will not fetch him back by duty";
  - Father's books move into the house paragraph, before "Where I would go after";
  - "That was why I told Mr. Vance.", "without being asked" and the black-thread trust line are cut, so the paragraph opens "Mr. Vance came by";
  - "I know. That's why you're not going to tell him.";
  - "the bottom of the step";
  - "it never came back to me";
  - "It held fast, the way it always had, only running uphill." (chapter 19's rail ran uphill; Pass B).
- **The close:** the author added no reply at the rail, so it ends on Henry's words.
- **Knock-ons:**
  - Cutting "That was true enough" leaves the trim unmarked: the shirt is still called a boarder's.
  - The black thread no longer appears.
  - No canon fact changes.
- **Checks on r3:** `outline.py check` 0 errors; voice bands all inside (mean 18.0, "and" 45.0, "which" 1.8); walk-ons 0 over; canon lint clean.

- **15:50, the author:** keep the prose and the beats; two structural fixes.
  1. Pure narrative past, unfolding inside the Monday:
     - the day's present in simple past;
     - June, 1838, the July quickening, Caleb at the gate and Pruett's habits in past or pluperfect;
     - everything ahead of Monday in the past-future (would come, was due, would have);
     - no "this morning", no "This afternoon", no present-tense essay clauses.
  2. Her hands tied to the house:
     - **the tub and line in the morning,** where the boat, 1838, the quickening and the letter surface;
     - **inside to the parlor shelves while the wash dries** ("While the wash dried in the heat I went back inside to the parlor shelves"): the preacher, the coat, the spectacles, the books, her unsettled future, then Caleb's July visit;
     - **the afternoon at the step with wet sleeves,** when Pruett comes up the walk in real time.
- **r4** (1,218 words):
  - a new line at the line: "I pinned the rest along the line in the dry heat, and the first sheets were stiff before I reached the end of it";
  - the afternoon opens "In the heat of the afternoon I took the parlor rugs out to the front step to beat them, with my sleeves still wet from the rinse water", and she tells him "with my sleeves wet and the rug beater in my hand";
  - every present and future clause moved into the past or past-future ("a woman could miss", "would have found him", "I would not fetch him back by duty", "would stay on their shelves", "would have Father's name");
  - "the dinner bell brought the men to table" and "It would be here by Christmas", to thin "boarder" and "come".
- **Checks on r4:** `outline.py check` 0 errors; voice bands all inside (mean 18.7, "and" 44.4, "which" 1.6); walk-ons 0 over; tic report clean. The reading copy was updated in place (rev 77).

- **15:56, the author:** the reader never sees her lows; spend the margin on four physical beats.
- **r5** (1,410 words):
  1. the shirt reached past every morning, keeping "the smell of him a long while, and the set of his shoulders", and slow to go under the soap;
  2. a July night at the kitchen table with Father's inkwell and a clean sheet, "Three lines would have done it", the back stair "where no step came now", "I put the sheet away clean" (no letter exists, so canon is untouched);
  3. the walls named: a back room in Stockton or San Francisco, sewing until her shape gave her away, nothing in Missouri, the rains due with the child;
  4. the crack after the second ask: "I had my face fixed for it", and her hands red from the rinse water until she could trust her voice.
- **Two corrections to the suggestion:**
  - no "Wednesday boat": the river boats' days are not sourced (research §3);
  - "back up the river by the fall", not "before the month was out": a letter to Honolulu takes about the month to reach him.
- **Three sentences split** to keep the short-sentence band (under 8 words: 16.0%).
- **Checks on r5:** `outline.py check` 0 errors; voice bands all inside (mean 18.8); canon lint clean; walk-ons 0 over. The reading copy was updated in place (rev 80).

- **16:06, the author:** one structural stitch and four polishes.
- **r6** (1,413 words):
  - the steamer and the wedding are now Henry's news on the step ("He stood a minute more and told me of the steamer for Panama on the first of September"), which also shows he checked the sailing before he came up the walk;
  - the name is her thought as she watches him go ("Then Henry went down the walk … thinking that if the child was a boy he would have Father's name, and Henry's");
  - "stood over the tub holding it";
  - "While the wash dried I went back inside to the parlor";
  - "with my sleeves still damp from the scrub pail";
  - "I looked down at my red hands on the handle of the beater until I could trust my voice".
- **Checks on r6:** all pass (mean 18.8, under 8 words 16.0%); canon lint clean. The reading copy was updated in place.

- **16:22, the author:** "I made some edits", and asked for a tense check against the 15:50 rules ("either followed or broken intentionally").
- **r7** synced from the reading copy (rev 120, 1,405 words):
  - "When he'd run off in 'thirty-eight I'd gone down the lane";
  - "I'd sat down at the kitchen table";
  - "I gave him no yes or no. I told him first" became "I told him the whole of it";
  - "Yes, Henry," I said. became "So I said yes.", so "Henry" now first appears in the narration ("Then Henry went down the walk").
- **The audit.** The hierarchy stands:
  - Monday in simple past.
  - Each flashback enters in the pluperfect and may slide into simple past once anchored (June, the July night, Caleb), then returns on a Monday action: "While the wash dried", "In the heat of the afternoon".
  - What is earlier inside a flashback takes the pluperfect: 1838 inside June, "No kettle of mine had boiled over" inside July.
  - What lies ahead takes "would".
- **Breaks kept on purpose:**
  - the slide into simple past inside each flashback;
  - "This time I stayed in the kitchen" (June, after its entry; 1838 nests in the pluperfect before it);
  - "Ruth said" (Scripture, outside the day's chronology);
  - dialogue in its own tense;
  - "now" in "where no step came now" (July's now) and "had a preacher for the station now" (Monday's).
- **Laid in the doc as suggestions** (five, each alone):
  1. "I had reached past the collar" (a summer habit before Monday);
  2. "It had kept the smell";
  3. "it had never come back to me" (the winter, before Monday);
  4. "and that the new preacher would marry us" (so the wedding is Henry's news, not her narration);
  5. "with my sleeves damp" (not tense: it matches "damp from the scrub pail").
- **Checks on r7:** `outline.py check` 0 errors. The short-sentence share is 14.9% against a floor of 15%: the cut of "Yes, Henry," I said. and "I gave him no yes or no." took two short sentences. The targets are provisional and recalibrate on the draft, so this is not a fix.

## The lock (21 December 2026)

- **16:35, the author:** "I accept the five suggestions and the exceptions you listed. Please sync and proceed to lock." The five were accepted in the doc and synced. The exceptions are recorded in the record's note.
- **Locked** at r8: `locked = 2026-12-21` in the chapter, and the record's status is `locked`. 1,405 words. All checks pass except the provisional short-sentence band (14.9% against 15%; `CR-108-R10` D-3).
- **Canon amendment:** `book-agent/revision/CR-108-R10.md` (I-2 locked before 1.1.5, so it takes R10, and 1.1.5's becomes R11). It holds A1–A8 and one fact change (Pruett into `canon_facts.toml`, born about 1811), plus D-1 to D-4 for the author. `preflight.py --draft` 0 errors; `cr_facts.py preview` impact list empty. Fresh-context review sent.

- **Fresh-context review of `CR-108-R10`:** nothing blocking; six should-fix.
- **Revision 2 takes all six:**
  - Silas is born in December 1851, with no day fixed;
  - "She writes him no letter in 1851", not a lifetime rule;
  - Caleb's "pouch of returns for the Mines office";
  - Pruett's knowledge is her reading and stays OPEN (new D-6);
  - the superintendent is PROPOSED and limited to 1849–51;
  - the impact notes list `manuscript/AGENTS.md`, `abigail.toml` and the bible's "undelivered letters".
- **Revision 2 also takes three of the review's lesser points:**
  - the chapel set back on its blocks after the flood (PROPOSED);
  - D-2 narrowed to interchapters told from inside one day;
  - D-3 approved but provisional.
- **New D-5:** extend CR-107 rule 3 to every point of view, first person included. L366's statement of the wish as fact is noted as OPEN (it predates this CR).
- Preflight 0 errors.

## Integration (21 December 2026)

- **16:48, the author:** "I approve D1, D2, D3, D4, D5, and D6. We are good to integrate and run the full checks."
- **`CR-108-R10` integrated:**
  - the register entry, and Pruett in `canon_facts.toml` (`cr_facts.py apply`);
  - hidden notes at L382, L744 and L1506;
  - CT-PASTOR-DAUGHTER, CT-HENRY-PRUETT and CT-CALEB in the bible and the registry (profiles synced), with "undelivered letters" aligned to Hannah Thorne's;
  - `historical_background.md`;
  - the CR-107 note, with rule 3 extended to every point of view;
  - the tense rule in `manuscript/AGENTS.md`;
  - `abigail.toml` and `abigail.md` approved but provisional (short sentences 12–35%);
  - I-2 in the root `AGENTS.md`;
  - `approved_change_index.md` synced.
- **Checks:**
  - `preflight.py --integration`: 9 of 9;
  - `validate_character_docs.py`: valid;
  - `voice_check.py`: I-2 inside every band;
  - `outline.py check`: 0 errors;
  - walk-ons: 0 over.

**Resume here:** I-2 is locked and integrated. Next: section 1.1.5 starts at Stage 1 (brief, then G1); its amendment is `CR-108-R11`. The branch `manuscript/I-2-brief` is pushed, with no PR yet.
