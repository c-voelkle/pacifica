# I-1 Jessie Benton Frémont, Washington, June 1847: notes

Decisions, waivers, review rounds and the lock log for this interchapter (`manuscript/PROCEDURE.md`, scaled).

## Decisions before the brief (15 December 2026)

- **Procedure** (author, 23:07–23:22): I-1 goes through the section procedure, scaled to one scene: brief and record at one gate (G1), research, draft with checks and a fresh-context review, then one reading and the lock (G3/G4 together). I-1 is drafted after 1.1.3's G2 and before 1.1.3's chapter 13 (1.1.3 brief, Q17).
- **First person, the pilot** (author, 23:22): "I agree on the two rules and the decision to pilot it with Jessie first - it may not work equally well for all interchapters so there should be allowance for exceptions as well."
  1. The narrator speaks from inside the time, never after it: past tense, as from the same days, no stated listener, no knowledge beyond the heading's date.
  2. An interchapter is not a document unless its brief says so; by default the Chronicler does not hold it.
  - Exceptions allowed: a later brief may choose close third person or a document form and says why.
- **Jessie's voice file:** `style/voices/jessie.toml`, proposed with the brief; targets provisional until calibrated against her own prose (brief Q8).

## Stage 1 (15 December 2026)

- Read for it: CR-110 §A0.7, §A3.1, D-14–D-39; L286, L288, L291; CR-108 §A4.2 and D-22; 1.1.1 `02-taos.md` (`carsons-letter`, locked: the letter's Taos passage is fixed text); 1.1.2 `10-gavilan.md` and `12-the-gate.md` (Carson knew Elias at Gavilan; the Colonel hanged outside the Taos jail beside five other men).
- Found: CR-110 §A3.1.1 still says "in the Taos plaza … beside Hipólito Salazar"; CR-108-R4 and the locked 1.1.2 supersede it (brief §3).
- Brief: `brief.md`, ten open questions; branch `manuscript/I-1-brief`, PR #114.
- G1 doc: "Pacifica I-1 · G1 · Jessie Benton Frémont, Washington, June 1847", https://claude.ai/artifact/RiJFtUXsnAHqu2vJg9hf8H (project c81f750c-302d-4a84-8f0b-f9075d094ede, body ba82ade6-2f26).
- 15 December, 23:35: the author's notes on the interchapter's challenges folded into the brief: what the house can know in June 1847 (§3), the one-evening-one-desk hinge (Q2), when Jessie connects the boy to Thorne (Q3), the locked paragraph passing obliquely (Q4), the materials of her motive (Q5), the channel for "renegade dragoon" (Q10), the sources on his computer for Stage 3 (Q11). The Larkin memorandum's arrival is told in I-1, so 1.1.3 need not tell it.
- 16 December, 06:33: the author asked in what capacity Caleb held the seven Bears. He held none: the brief had overstated it. The seven were the Republic's prisoners at Carquinez on Castro's order (12-the-gate.md); Caleb lived there, wounded, and walked at their head to the gate. Q10 corrected.
- 16 December, 06:57–07:06, the gate stare and the channel (Q10, decided): the author finds the stare at the gate works as written and that nothing in it suggests Cantúa's killers (that stays `unsaid`); a man who keeps his grievance to himself would be too convenient. His decision: the man reports to Frémont that he was brought there by an American who had fired on Americans, meaning Elias, whose American English says American (he cannot know of the 1845 naturalization). Frémont misunderstands and thinks of Caleb. Frémont's letter names Vance; Benton coins the phrase. For canon with the next amendment.
- 16 December, 07:09–07:18: the author pointed out that a direct report would invite the follow-up ("the tall one with the sling?") and undo the mixup. Decided (variant A): it travels as camp talk. The witness tells it once among the other six and Sutter's people; the six, who knew Caleb by name and saw nothing at the trees, supply "Vance"; the battalion's talk carries it; Frémont, not in the room, writes from it in the winter of 1846–47. "What matters for canon is that the sequence is believable." The five-step sequence is in the brief (Q10) and goes into canon with the next amendment.
- 16 December, 07:27: the follow-up question cannot carry a description the witness could deny ("the tall one with the sling?"); it is a question about who brought them in, answered with a name. Step 2 of the Q10 sequence reworded.
- 16 December, 07:28: the question is asked later by Sutter's people, not in the witness's presence. Step 2 reworded.
- 16 December, 07:30: the author: someone can even confirm "the tall one with the sling" as Vance later, just not with the witness. Step 2 says so.

## G1 and Stage 3 (16 December 2026)

- **G1, 08:16:** "I approve all the recommendations for q1- q12. You can proceed to the research stage and I give you read access." Q13 open.
- **Stage 3:** read-only access to `Documents/Pacifica/Research` granted; Sides and Inskeep read for June 1847. `research.md` written: findings F1 (Benton in St. Louis), F2 (the evening between 8 and 14 June), F3 (mother in St. Louis); four pins in `whereabouts.toml`; the letter's full text around the locked Taos paragraph, two particulars marked as proposals; the voice calibrated on about 800 words of her letters (`which` raised to 6, semicolons lowered to 3).
- **Amendment name:** 1.1.1's G4 round (PR #113) has taken `CR-108-R5`; 1.1.3's amendment becomes `CR-108-R6`.

## Stage 4 (16 December 2026)

- **08:28:** the author approved research findings F1–F3. The two † particulars of the letter's full text (the marker at Ranchos; "& I had her stop") were not separately decided: the page uses "I had her stop" (it is the approved build: Carson stops her) and leaves the Ranchos marker off the page.
- **r1 drafted:** `the-letter-book.md`, one scene, about 1,190 words, first person. Checks: `outline.py check` clean; `voice_check.py` all five targets in band after one revision (short sentences 33%→22%, long 9%→7.5%); `lint_canon.py` clean; `lint_book_tics.py` flagged "letter" and "read" (inherent; two "letter"s cut). Fact audit: every checkable statement traced to research.md §2–§3 or to 1.1.2 (12-the-gate.md, 10-gavilan.md).
- **Reviews:** Pass A (canon and craft, blind packet) and Pass B (blind reader, the reader edition so far) sent to fresh-context reviewers.
- **r2 (Pass A + Pass B applied as one list):** one desk throughout (Carson at the library table, Jessie at Father's desk); "my husband's letters to me from California" anchors the "I" and fixes why Benton needs them; Polk's evasion of Monday 7 June as one clause of danger; her stated motive and rule cut ("two years making him speak…", "I mended nothing but the spelling", *came* for *come*); the because-clause and the closing "that month" line cut (near-leaks, and a breach of rule 1); Gavilan now "the morning we pulled out" (agrees with the cold ashes at first light); "the old Spaniard" now "a man of Father's age" (Frémont met Elias at Monterey in English, ch. 10); Byron quoted exactly (1819); "devils enough" cut (not in Jessie's account); Lily, Josefa, Narciso and Pablo named at first mention; "drawn up with Mr. Larkin"; salutation written into a space left at the head when the name is given; ends on the letter-book, under the letter to St. Louis (CR-110 A0.7.1). Checks: voice all five OK; outline, lint_canon clean; 1,116 words (target 1,300, −14%).
- **Not taken:** Pass A C6 (the second winter is 1835–36, so "eleven years" agrees with 1.1.1's "eleven years later"); L7 (the Vance misattribution stays unremarked; that is the Q10 design).
- **Raised for the author:** C5, Jessie's departure with Carson for St. Louis on 15 June (Inskeep) against CR-110 A3.1.6 (Carson goes home to Taos; Jessie in Washington that winter).
- **Reading copy (G3/G4):** "Pacifica 1.1.2a · Interchapter I-1 · The Letter-Book (r2)", https://claude.ai/artifact/3nwuVAcyyvkr2KRWyHL2F2 (project 169c9555-3d30-43a7-8b1e-874d37ef3689).

## Voice recalibration, r3 (16 December 2026)

- **09:50, the author:** "The prose still reads a bit generic. Did you calibrate the drafter to any of Jessie's autobiographical or epistolary work?" Answer: no; numbers only, from 800 words quoted in Inskeep.
- **09:59, the author** sent Herr & Spence, *The Letters* (1993), *The Will and the Way Stories* (1891), *Far-West Sketches* (1890), *A Year of American Travel* (1878); saved to Research/02. Asked for "an authentic sounding calibration of Jessie's voice for the telling of this evening".
- **Recalibration:** research.md §5 rewritten; `jessie.toml` rewritten on 16,400 words of her letters (targets and the corpus figures); `voice_check.py` gains dashes, and, but, for per 1,000.
- **r3 drafted** in her letter voice, then given to a fresh reviewer with her letters of 1843–47 and the 1891 account (score 5/10: "Penelope Fitzgerald playing Jessie"). Applied: indignation for her husband in place of irony; anger at the President's civility; fragments and one-line beats folded into her sentences; Carson on fire at the Blackfeet (1891: "kindled to fury"), not deadpan; Carson's speech normalized in her narration ("I came", "taught him"; dialect stays only in what she leaves in the letter: *you was*); fewer verbatim 1891 lines; *le bon temps viendra* as their motto, not a sign-off; "Lilly" as she spells it. Kept against the reviewer: the 1819 Byron text (the book is open); the Department line stays in direct speech but reworded.
- **Checks:** voice all nine OK; outline, lint_canon clean; 1,504 words (target 1,300, +16%).
- **For the author:** "Lilly" (her spelling) against "Lily" in the cast and the book so far.
- **Reading copy:** the same doc updated to r3 (rev 2), https://claude.ai/artifact/3nwuVAcyyvkr2KRWyHL2F2.
- **10:38, the author:** "I think she stays. Lilly is fine. Q13 is approved." Applied: whereabouts note, brief §8, research §2; Q13 note on the gate's record (prose unchanged); "Lilly" in the brief, research and profile.
- **10:48, the author:** to a contemporary reader "Mr. Frémont" does not read as her husband. Kept her usage (178 times in her letters to Lizzie Lee; "my husband" none) and tied the name to the marriage twice: "the motto Mr. Frémont and I have kept since we were married" (P1); Lilly asks Carson "about her papa, whom she has not seen in two years" (Frémont left in June 1845). Voice all OK; doc at rev 4.
- **10:58, the author:** the tenses are confusing (I had written / Father is / he had asked / stood / received / had brought). Cause: two schemes mixed. The present was meant as her narrating moment ("this evening", from inside the days, rule 1), but it sat between pluperfects, and several earlier events slipped into the simple past ("received", "came back", "gave"). Fixed to one scheme: the evening in the simple past, everything before it in the past perfect, no present tense outside dialogue (habits too: "which he never did", "as he always did"). The author's paragraph breaks in the doc (P1 split in three at "The President" and "But the worst") mirrored in the file. Doc rev 24. Rule 1 still holds: past tense, as from the same days.
