# 1.1.5 notes

## Carried in from 1.1.4 (G1, 19 December 2026)

The author moved two items out of 1.1.4's summer bridge (C1) and into 1.1.5's opening 1851–52 bridge, where they pay off (1.1.4 brief, Q8 and §10):
- the Treaty of Monterey of 1850, which fixes the eastern border with the United States (L368). The Comstock crosses that border in 1859 (L596);
- the underweight coin of 1850 (L328). Later canon cites it as the one rule that was his before any of the staff's: "he printed the underweight coin of 1850" (L497).

## Stage 1 (21 December 2026)

- Branch `manuscript/1.1.5-brief`, from `main` after PR #115 (1.1.4 and I-2, CR-108-R10).
- `brief.md` drafted from the skeleton (`section.toml`, `plan`), canon L382–L602 after CR-108-R10, CR-111 §A0–§A4, CR-112 §A7.1–§A7.2, CR-110 A1.3–A1.5, CR-027, CR-075, CR-088, CR-099, and the threads due (`occupancy-instalments`, `charge-afterlife`, `the-assayer`, `manjiros-passage`, `lot-friendship`, `mahele-mirror`, `american-river-farm`, `mounted-police`, `the-hairline`).
- Proposed: seven chapters (25–31), twenty-six scenes, about 18,250 words before Q1's trims (about 17,450 after); Victoria enters in chapter 27; seven Chronicler passages; the archive slot at Sutter's petitions.
- Found on the way: the hairline's canon gap (Q9: canon has him buy part of Quiroz's quarter as Superintendent in 1852 and is silent on his shares as First Minister); the skeleton joins the 1856 chant to the 1857 songs, which canon keeps apart (Q14); CR-111 §A3's private warning and Caleb's sample letter are superseded by L530 and L547 (brief §3).
- Victoria has no voice profile yet (Q4).
- Revised 18:40 on an outside review the author forwarded: the section prepares I-4 (negative space, three breadcrumbs, C7 as springboard, CR-099's three pressures, the rain at Nuʻuanu); chapter 30 ends on the stalemate; Rincon Hill kept at 550 with eight trims elsewhere (17,450 words); Kawaiahaʻo 1,050 with *back from Edo*; Caleb's letter quoted in C6; Lot tells Victoria he cannot swim; the Kiyoshi guard on the last scene; Hikozō's landing to Stage 3. Brief and G1 doc both updated.
- Revised 18:55 on a second outside review the author forwarded: C3 cut (Walker and the licence into *The mission*); six Chronicler passages; the firehouse's turn sharpened (Option B; Option A the alternative); *The first clause* 750 with the Plutarch and the fellows; *The surf* ends with the two of them alone on the sand; the Hisa breadcrumb moved to *Rincon Hill*, 1857 (the channel runs from 1855); the *Kanrin Maru*'s engineers ask to see Carquinez (L450); Caleb's stillness at the gate; seven chapters kept; 25 scenes, 17,450 words.
- Revised 21:10 on a third outside review the author forwarded: *Staging for Stage 2* (the hall outside the doors; the register in the yard; Hisa's report in his coat and Sherman's house half packed; the first clause's props to a clause each; temperature and speed; *The Plaza* the next morning); Victoria's narration anchored in what Elias never notices (Q4); the Q7 tie-breaker, B recommended. Words unchanged.

## G1 (21 December 2026, 21:38)

"I approve them all, laura standish for victoria and option b for q7." Recorded in brief §10: Q1–Q20 as recommended with the three reviews' revisions; Victoria's speech modelled on Lady Laura Standish (Trollope, *Phineas Finn*); Q7 Option B.

## Stage 2 (21 December 2026)

- Seven chapter files, 25-strangers to 31-two-oceans, twenty-five scene records with `build`, `unsaid`, `weight` and targets (17,450 words); `section.toml` carries the synopsis, the turn and the chapter list.
- New threads: `broderick-ally` (the firehouse → Benicia), `cannot-swim` (the stream → the surf), `shermans-price` (the bank → Rincon Hill), `hisas-name` (Rincon Hill → the Edo report), `the-chant` and `kalama-promise` (open, for later sections). Paid off: `occupancy-instalments`, `manjiros-passage` (twice), `mahele-mirror`, `lot-friendship`, `the-hairline`, `mounted-police`, `the-assayer`, `charge-afterlife`, `american-river-farm`.
- `chronicler.toml`: six cards; nineteen papers and the silence `elias-and-1851` entered in the finding aid; the record sheet renders.
- `style/voices/victoria.toml` is a placeholder so the check knows the voice; Stage 3 calibrates it on Lady Laura Standish.
- Corrected: the brief and the skeleton quoted CR-112 §A3's sample for Castro's last meeting ("How deep was the Pájaro?" / "To the hub" / "I was never yours"); L602 governs (what the boy would have done had the rider said the ford was wrong; why the Assembly believed him). The stub follows L602 and asks at G2 whether the skeleton's line may open the exchange.
- Checks: `outline.py check` OK (0 errors; 3 old warnings in chapter 24); `chronicler.py cards` and `catalog` clean.
- Fresh-context outline review (21 December 2026): 29 findings, all applied. Canon checked first (L384, L391, L407, L418, L445, L541, L544, L386, L523). Main changes:
  - `the-hall` becomes `the-canvass`: canon has the canvass in person through the summer after the convention, in the mining counties (L391); "tyranny" is the accession men's word and "waits for 1856" the narrator's.
  - C4 (`three-reasons`) moves to open chapter 28, ahead of the treaty table, so that C4 and C5 no longer meet at the 28–29 seam; the appointment then becomes the reason he comes to Puʻuloa as a government (G2 question: the skeleton says "then").
  - `the-bank`: Elias writes the plan down and the question is L541's; it enters on a match struck.
  - `benicia`: Marcus plans the landings and enrols the men at his table; the scene stops on the wharf. `the-plaza` is the second morning (L544).
  - `the-first-clause` by day at the works with Genth's proof (Carson Hill quartz, L523), not a night desk (1.1.3 `two-papers`); `the-yard` without a scale (1.1.4 `manjiro`), a draft on Álamos.
  - Victoria about thirteen in 1851 (L407); she is the serious student of law, he the energetic builder (L418); Santa Barbara out of her POV.
  - The C1 and C7 questions recast as why/how; the silence becomes `elias-in-1851` (L384: he could not have stopped it); C7's marginal query is the Satsuma runners; finding-aid fixes (Harris's treaty, Honolulu, the police act's merge flagged).
  - Leaks and stops: the stream (no "Arkansas" in the record), the list ("three years" left unsaid), mid-motion stops for the list, Puʻuloa, the Pájaro, the first clause; the paper motif varied (the purser's voice at the wharf).

**Resume here:** G1. The author reads `brief.md` (G1 doc: https://claude.ai/artifact/3W74mCgZWEkNmYYcvDExvG) and decides Q1–Q20; then Stage 2 stubs the chapters. The amendment is `CR-108-R11`.

### G2 doc (21 December 2026)

- Scene records for G2: https://claude.ai/artifact/6xe8bD96zLgBqRCp7gVmJf. It holds the stubs (chapters 25–31), the Chronicler's record sheet and four questions: Castro's exchange (skeleton line vs L602), C4's place before Puʻuloa, the canvass in place of the hall, and the record sheet's open fields (holdings, Sutter's account, the followers' accounts, the Edo report's maker, the police act as two papers).
- Waiting on the author's G2 decisions. Stage 3 does not start before them.

### Fourth outside review (21 December 2026, 23:40), worked in before G2

Checked against canon first; all adopted.
- **C4 undone from before Puʻuloa.** L530 puts the First Ministry "by late 1855" as "the next stage" after the Treaty of Honolulu (L420), and Vallejo's reasons (the Confederation, Hawaii treating with a government) look forward to 1856. The Stage 2 stub had Elias bring the 1855 treaty as First Minister: wrong; he brings it as Superintendent. C4 and C5 merge into one passage, `the-handbills` (550 words, 1855-10/1856-06), opening chapter 29, on L535's chain: Broderick's members carry the First Minister's majority. Chapter 28 is POV only (puuloa → the-stream). Five Chronicler passages now (C1, C2, C4+5, C6, C7). The `three-reasons` card is folded into the `the-handbills` card. puuloa and the-stream redated 1855-05/1855-07 (Stage 3 dates the treaty).
- **kanrin-maru** is one day, some days after the landing: Manjirō and the engineers onto the Carquinez boat, the Honolulu packet's mate calls the news through his trumpet. The birth is said on the page; the Kiyoshi guard holds.
- **the-pajaro:** both lines recommended (skeleton opener, then L602). Elias's answer grounded in fact: he crossed the ford himself, so he would have taken the rider back and shown him the bend; never "gone anyway" (Reuben on the Arkansas).
- **kawaiahao split** into `kawaiahao` (450, the church) and `nuuanu` (600, the rain); `kalama-promise` now planted in `nuuanu`.
- **the-first-clause:** yard, then the daylit office; "Print it" on the proof, the clause on his own sheet; the Plutarch on the office table.
- Leftovers: the Edo card's limit (the furnace after dark and the interpreter's hands at the tongs); the Edo report never names the interpreter (CT-UEHARA-HISA out of `mentioned`); the-yard's reveals (same yard).
- **Hindsight in `unsaid`:** sixteen ("that she liked arguing with him, and that is what makes her uneasy"), the-canvass ("that the accession man's word, tyranny, has no figure to answer it"), rincon-hill ("that he would have paid more"; the review's "that Sherman's last condition will be tested" is itself hindsight), and the-first-clause, by the same rule ("that he read the paragraph about the girl twice").
- Scene count stays 25; targets about 17,400 words.

## G2 (author, 22 December 2026, 08:16)

- **Q1 approved as revised.** In Castro's last scene the skeleton's "How deep was the Pájaro?" / "To the hub" opens the exchange, then L602's question follows. Elias would have taken the rider back to the ford and shown him the bend. Stage 4 writes the line; CR-108-R11 records it.
- **Q2 approved as revised.** C4 and C5 are one Chronicler passage, `the-handbills`, opening chapter 29.
- **Q3 approved.** The canvass replaces the hall.
- **Q4, the record sheet,** as the author ruled:
  - **The police act is two papers:** `sf-police-ordinance-1851` (the city's rate, merchants on the police board, fire companies private) and `court-amnesty-act-1852` (daily court, stone jail, grand jury, amnesty for the rolls, militia, revenue guard). C1 names both in one sentence; the ordinance is background on the card so the 400-word budget holds. The silence `elias-in-1851` now cites the act.
  - **Sutter's reminiscence** is a dictation of about 1876 to a pioneer-history collector, for posterity. It is held in a San Francisco collection, with a transcript in the Thalassia Archive.
  - **The followers' accounts** were collected in 1887–88, just after his death in August 1887 (L1196), in a bilingual memorial series. They are held as a bound folio and clippings. Caleb's July 1856 letter is their foil.
  - **The Edo report** is by a metsuke's subordinate set to watch the foreign quarters and the mint, not a foreign magistrates' clerk. It is held in the inspectorate's files, which passed to the Foreign Ministry at Tokyo; the Chronicler reads a transcript in the Thalassia Archive.
  - **Where the rest are held:**
    - Caleb's letter: Elias's private papers.
    - The minute book of 1851: the Mercantile Library and the Pioneer Society, with a copy in the Thalassia Archive.
    - The handbills: the broadside boxes in the Thalassia Archive, and the Mercantile Library.
    - Sherman's resignation: Vallejo's executive files.
    - Harris's treaty: the United States' treaty series.
  - **Every other record** of the Republic and the Confederation is approved as drafted.
  - **Filled by analogy with Sutter's dictation, for the author to confirm:** Vallejo's later papers, whose audience is posterity and the collectors who asked the founders for their memories.
- Stage 2 closed; Stage 3 begins.

## Stage 3 log (22 December 2026)

- **Sources staged** from the author's research library (read-only access granted 22 December): Bancroft VI (text), Kuykendall II, Williams's *Broderick*, Sherman's *Memoirs* (EPUB), Marszalek, Hurtado, the Liholiho journal, Lavender and Rosenus. Trollope's *Phineas Finn* came from the Standard Ebooks repository on GitHub, since Gutenberg is blocked here. Web sources for the *Kanrin Maru*, the shogunate's offices, Kawaiahaʻo, the 1851 hangings, Heco and the song are marked [S~].
- **Whereabouts:** six pins (Heco, Sherman, Manjirō, Castro, Alexander, Wyllie) in `whereabouts.toml`; `outline.py check` passes.
- **`research.md`:** particulars for all twenty-five scenes, the Chronicler's readings for the five passages with the referee's checks, and fourteen decisions (R1–R14) for the author.
- **Victoria's voice:** `style/voices/victoria.md` (the voice sheet) and `victoria.toml` (provisional targets measured on Lady Laura's speech, 3,805 words, and two contrasts). Recalibrate on the first draft of `sixteen`.
- Decisions sheet for the author: https://claude.ai/artifact/QFSb6y12KDpEE4GbG2xMqf.
- Next: the author's decisions on R1–R14; then Stage 4, drafting, chapter by chapter, each delivered as a reading copy in a Claude Doc.

### Stage 3, outside review of 22 December 2026, 09:29 (applied the same morning)

The author forwarded a review of R1–R14 with four areas to deepen before Stage 4, and approved R1, R2, R4, R6, R7, R9, R12, R13 and R14 as recommended.

- R3 revised: the revenue guard does not exist until the winter of 1851–52 (L386), so the castaways are in the customs house's care aboard its harbour cutter, and Kohler brings the boy ashore.
- R5 refined: the packet takes 14–20 days; birth about 4–8 March 1860, wharf about 25–28 March. The *Kanrin Maru* sails under the Treaty of Edo with no American aboard; Brooke is never on the wharf, and the *Powhatan* is not mentioned.
- R8 confirmed (Clark, kahu 1848–63); R11 confirmed (the Kinza at Nihonbashi Honkokuchō).
- R10: the review's pushback (the rope under the adobe customhouse's beam) is declined on the evidence: the adobe burned in 1851, so it does not stand in 1856. Recommendation unchanged; for the author's word.
- R14's three discoveries are carried into the notes of `puuloa` (Hale Aliʻi), `pua-hau` (Kalākaua the Sunday partner; Liliʻuokalani at her elbow) and `kawaiahao` (Liliʻuokalani; Clark reads the rite).
- R15 added (open): the ride goes out the ʻEwa road, and the gray throws him into a stream running down to the lochs.
- `the-yard` narrowed to 1852-09/1852-10, before Sacramento's fire of 2–3 November 1852. `the-canvass` is set at Columbia.
- research.md deepened in the four areas: Oʻahu outdoors (the ʻEwa road, riders, Helumoa, *pākākā nalu*, Waikīkī's taro); Hale Aliʻi and upper Nuʻuanu (Kaniakapūpū, Hānaiakamalama, the Pali road); California 1852 (Columbia's water of 1 May 1852 and its limestone; the telluride loss); Tokugawa bullion (koban, ichibu, 1:5 against 1:15, the Kinza). The night room's apparatus stays [V] for I-4's brief.
- Author, 22 December, 10:01: R10 as recommended (no clause; the review's pushback declined), R15 the ʻEwa road, and R3, R5, R8, R11 approved as revised. All fifteen Stage 3 decisions are decided; Stage 4 can begin with chapter 25.

### Pass B rebuilt before Stage 4 (author, 22 December 2026, 10:04)

The text before chapter 25 is 66,041 words, past the old packet's 60,000-word stop. On the outside proposal the author forwarded and the drafter's recommendation, adopted: two blind readers for every chapter (B1 continuity, B2 natural memory), a whole-section B2 at Stage 5, and reader memory written at each lock. Built: `tools/blind_packet.py` (`--mode continuity|reader`, `--section`, recall by threads and rarer people), `manuscript/review/blind-reader.md` (both prompts, the section read, the unsaid comparison), PROCEDURE.md Stages 4–6, `tools/prose_audit.py naming` (the "the boy" check), and the reader memory for 1.1.1–1.1.4, I-1 and I-2 (`manuscript/review/memory/`), for the author to read once. Packets for chapter 25: B1 about 25,000 words, B2 about 13,700.
- Author's read of the reader memory (22 December, 10:16): Marcus sworn 31 May 1851; the bucking gray is the Carquinez yard's; the leak of a name not yet on the page removed from the who-knows-what table; "running to the hub" in chapter 7's summary; a row for the executive rule of 1847; a who-knows-what row for the fording fear (Caleb left out: the page has not shown him told); the archive named from chapter 2. The memory for 1.1.1–I-2 is frozen.

### Chapter 25, r1 → r2: Pass A, B1 and B2 (22 December 2026, 10:20–10:40)

Three fresh-context reviewers: Pass A (the chapter with its records, canon L368, L380–L386, L435, L328, L497, L547, the brief's conventions, research §2 and C1's reading, the Chronicler's card and papers, the drafting rules and voices, and I-2), B1 and B2 (`blind_packet.py 25`, both modes). No unsaid line leaked; B2 sensed both of the table's (Caleb keeping something; the loss) and the firehouse's buried bargain. One fix list, applied in r2:
- **The table.** The wife no longer names "Miss Merritt" (she married as Sister Pruett under this preacher, and the narration said no known name was spoken): she says the house was left as clean as a pin. "Brother Hollis". The rail set "with a level". "Merritt had kept them" for the ambiguous "he". The wife sits in the chair that had been Abigail's (the build's particular). "and meant it" and "He stopped there." cut; "His fingers were still on the brim". Caleb's entrance starts on his horse. The town "hanged a man of its own in August" (Bancroft VI, p. 455); no unsourced streets of brick.
- **The bridge.** Opens on the four names (build; Pass A); the minute's place and its reasons entered; the Director's order restored on the assay (the paper's creator), so his hand is in the passage; the signpost and the balanced paragraph opener cut; the 61-word sentence split; the Treaty of Monterey and the Miners' Bank glossed; "the Committee of Vigilance" once. The Director's whereabouts, Marcus's drilling, "first regular unit" and "Kohler's friend" cut as unsupported by a paper (B1 noted the army already exists and that chapter 24 has Marcus drilling the police). It now stops on the per-fire payment, Broderick's contract. Finding aid: `committee-minute-1851` says now names the place and the reasons; `sf-police-ordinance-1851` says now names the per-fire payment (L386), for the author's word.
- **The firehouse.** Elias and Broderick ("the foreman of this house") anchored in the first paragraph; "the Howard Company … my old company"; "it's out"; fifty fires; "a stonecutter's son's" hand. The lodging is placed: the rooms over the Mines office on Montgomery Street; Kohler, with nowhere else to put the boy, left him there, and his letter told Elias the boy's story (B1's knowledge point); Elias came off the bark and went up the river the same night (Leaps: B2, A, B1). Hikozō gets a physical particular (the shaved crown growing out). The twenty words cut; the Colonel aside cut; "turned it once" once only.
- **Declined:** Pass A's claim that Kohler's alderman's office and the rail Elias nailed are unsourced (both on the page in chapters 18, 19 and 23); its "since November" cut (chapter 22); B2's suggestion to end the bridge on the Kohler line (the layer rule wins); Broderick's June fight against the Committee (the research's clause, left out as no paper of the Republic gives it).
- **For the author:** the contract's figure is set at a hundred dollars a fire (Stage 4 sets it). Pass A notes CR-111 calls the stone jail the city's, built from its own rate in 1852, while the Act's paper gives it to the Act; the prose follows the paper. Pass A also notes Broderick's research profile is "quiet and slow to anger", against G1's loud ward boss (Option B, kept). The firehouse is at about 720 words, the top of its band.
- Reading copy for the author (G3): https://claude.ai/artifact/CZjFhjCmByJkqVFMUfFdYP (Pacifica 1.1.5 · Chapter 25 · Strangers (r2)).

### Chapter 25, r2 → r3: the author's G3 notes (22 December 2026, 11:23)

The author forwarded his notes on r2 (no comments in the doc). Applied:
- **C1's hinge** restored: "What the Republic did have, it had in papers. A committee of merchants could neither draw them nor counterfeit them: a border another government had signed, and a coin's weight printed with no rope behind it." (Pass A had cut the earlier signpost; the author's note overrules it.) G3 carry-forward: the Chronicler keeps the one-sentence hinge between colliding papers.
- **C1 no longer pre-announces the firehouse:** the fire companies are left private "on terms the city and the companies were left to settle that winter". The finding-aid line for `sf-police-ordinance-1851` is restored to its G2 wording.
- **The table:** the Sacramento hanging cut; the islands sentence split; the narration's numbers taken out (the brief §6: a POV scene carries at most one number, in someone's hand), so the date of the steamer in Caleb's mouth is the scene's one.
- **The firehouse:** the reckoning carries no figure beyond Broderick's hundred dollars; his roll is "as long as your arm"; "when your law lets him"; "late", "not yet grown" for the narration's numbers; "A letter from Kohler" for the ambiguous "His letter". Kohler's alderman's office is sourced to chapter 18 in research.md.
- Voice bands re-met (Elias, Chronicler); the firehouse is at about 720 words.
- Reading copy r3: https://claude.ai/artifact/J6voySzVBhdmPzLbk4fTi3 (Pacifica 1.1.5 · Chapter 25 · Strangers (r3)).

### Chapter 25, r3 → r4: the author's edits in the doc (22 December 2026, to 14:20)

Carried from the r3 doc into the manuscript: Caleb's line is "I heard at the landing you were back" / "Since yesterday" (the author's thread on Rourke; accepted suggestion). In C1 the author cut the Treaty of Monterey and the hinge sentence, and rewrote the middle paragraph around the assay alone ("a paper of another kind … put in print in San Francisco before he sailed"); smaller cuts in the first and last paragraphs. The card's `docs` drops `treaty-of-monterey-1850` and its collision now reads without the treaty; the `cites` line follows. C1 is now about 360 words, inside its band; the Chronicler's measures are all in range. **Open for the author:** the treaty was handed to C1 by 1.1.4's G1 (Q8) and the brief (§4, chapter 25 row); it now has no place in the section.
- Author, 14:46: the closing paragraphs of the firehouse rewritten in the doc (r5): Hikozō is "the youngest" of the crew, the rest still aboard the cutter "waiting on a vessel bound west"; Elias went out to the cutter in November, remembering Manjirō at the Mines counter, asked the collector's leave and brought the boy ashore; Kohler's part and his letter are gone. R3 in research.md marked superseded. **Chapter 25 passes G3 at r5** ("with these last edits, we can move on to draft ch 26").

### Chapter 26, r1 → r2: Pass A, B1 and B2 (22 December 2026)

r1 drafted to the stubs (four scenes, about 2,750 words). Three fresh-context reviewers: Pass A (the chapter with its records, canon L339, L379, L388, L391, L394, L433, L491, L494, L497, L523 and CR-110 A1.3–A1.5, the conventions, drafting rules, voices, research for chapter 26, C2's packet, chapter 25), B1 and B2 (`blind_packet.py 26`, both modes). Applied:
- **The canvass.** Opens "The delegate pointed Elias up the steps with his pencil" (the three POV openers were one shot reworded; Pass A), so Elias is anchored at once (B1). The delegate is "from Columbia and a director of its ditch company", not Fentress (B1, B2 took him for Fentress). The residence fight is canon's: he led it a week before and dropped it "when Elias held to two" (L391; r1's "lost it to Elias in committee" was wrong, Pass A). The canvass is one stop of many: "since July … a few minutes at each, Mokelumne Hill and Sonora and the Feather River bars, and San Francisco between" (L391; Pass A, B1). The convention paragraph no longer opens on a topic sentence; Columbia is seen "from the top of the steps". The crowd's thoughts ("which they knew … which they doubted") are now a man at the rail and a laugh (head-hop; Pass A, B1). Cut: "He had not before asked them for anything" (states the turn, and ch. 24 had him ask the miners not to pay; Pass A, B1); "the longest thing he had said in public" (ch. 20, ch. 24; B1); the narration's "from the claim book to the coupon" (the speech and the hat man carry it; B1); "without looking back" (B1, B2). The speech prints "every dollar of it where you can read it" (B1). Ends "And who's going to read it to me?" / "Elias went down the steps to him" (no "Thorne!" call, which echoed ch. 24, and no held breath; B2).
- **The yard.** Opens on Quiroz's *Bueno* on the step, Elias behind him with the draft (opener; agency; Pass A). The vote's result, Elias's Superintendency and Alvarado's seat on the Council are a sentence here, after the vote (L388, L391; Pass A had Alvarado seated before the Council existed). The quarter is lode ground as canon has it: "the four claims ran back from the bar into quartz" (L394; B1 read ch. 13 as placer only). "A clerk inside" for the first clerk (Pass A). Elias answers the revolution line ("It's a slow one … It will take her years") and hands over the draft (agency; Pass A), so "Elias let that stand" is gone (ch. 22 echo; B1, B2). "By the coast road. I have been on enough ships" (r1's ship at Guaymas made no sense; Pass A, B1). "Caleb's hand", "at Caleb" (B1). The wave is "his hand up over his shoulder … as far as the gate" (r1's "a house he has slept in" leaned on the unsaid; Pass A). The woman carries a market basket (the sunbonnet doubled the beaver hat; Pass A). US spelling: installments (conventions).
- **Sutter's half-Life.** Las Mariposas is entered as the ruling enters every grant, with its grantor: Micheltorena's gift to Alvarado of February 1844, sold to Frémont (CR-110 A1.3; Pass A, so the page does not tilt to the register). "In the same term" (L394). Cut as verdicts or unsupported (layer rule; Pass A): "which every member who voted for it knew"; the dinner and the riflemen of 1844 (the fort is named, not retold); Querétaro and the coupon; "It does not fit … I leave the contrast where it stands" (A1.4: the reader knows whose Republic was mortgaged, so the Chronicler does not explain the misfit); "referred to a committee". Cut also "I have not been able to choose between them" (B2: every archive passage now ends on the same shrug; the card's limit is kept by not choosing). Sutter's dictation now mentions the godfather's grant confirmed and not the President's voided, and speaks of Thorne otherwise "as of the best of the young men who came to the fort", which carries canon's "the friendship survives, strained" (L394; Pass A) and the first welcome. The finding aid's `register-rulings-1852` and `sutter-reminiscence` says and omits are extended to match. "There is no Comparison after his Life" opens the coda (Pass A, B2: r1's opener announced the form).
- **The first clause.** Genth holds the smudge "up for Elias to see" (anchor; B1). His walk-on is his acid-stained fingers, not "a careful man" (Pass A: the shape, and "careful" came back for Manjirō). "It's our mill" / "It is your mill" (B1: r1's line had no reason). The stake: "It would go out with the quarter's accounts, under the Superintendent's name" (Pass A: printing cost him nothing on the page). "He took Manjirō's letter out of his coat" (Pass A: never taken out). The printer's boy is "inked to the elbows", and the second cap is gone (Pass A, B1). The record's synopsis no longer names a telluride (Pass A).
- **Declined:** Pass A's "since the winter" for the sheets (CR-049 dates *On the Public Arts* 1851–1854, so the first winter in Sacramento stands); its cut of "The quarter, at least, is whole" (B2 found it the payoff of ch. 17's "Half"); its call to cut the coda's contrast itself (A1.4 asks for it, unnamed); B2's wish for an Abigail beat (the stitches are the chapter's trace; the brief keeps her for chapter 27).
- **The telluride.** The stub had Genth name a gold telluride in 1853. Canon has the mill's loss (sulphides) in 1853 (L491) and the telluride named in 1858 (L523), so Genth says "Sulphur, partly. Partly something worse … I cannot yet say what." Logged for the author.
- **For the author:** Hikozō. Canon has him find shelter in Elias's household and make a life beyond the shipwreck (L435), while "some of the castaways" go home through Naha in 1852–53; the whereabouts pin ends in March 1852, when the castaways are shipped out. Chapter 26 says nothing of him, and B2 missed him. Does he stay with Elias after March 1852 (then a clause in chapter 26 or 27), or go with the others?
- Checks: outline OK; walk-ons 0 over caps; voice bands OK; POV punctuation clean; Chronicler audit clean; tests OK.
- Reading copy r2 for the author (G3): https://claude.ai/artifact/XdnU9vbn81CtSB4RHgZsFk (Pacifica 1.1.5 · Chapter 26 · The Register (r2); doc 7f360caf-c696).

### Chapter 26, r2 → r3: the author's review (22 December 2026, 15:14)

The author forwarded a review of r2 (five points). Checked against canon and applied:
- **The yard:** Caleb's Gila and Quiroz's ships did not connect: now "Through Los Angeles and down. The Gila is too dry this late."
- **Sutter's half-Life:** the misfit is restored as one dry sentence after the contrast, "The Republic that voided the Sobrante had been in the London bondholders' books since April 1848", from `bondholders-minute-1848` (added to the card's docs, so the layer rule holds). This overrules Pass A's cut; brief §8 and CR-110 A1.4 have the misfit stand, and the sentence states it without explaining it. "Plutarch left four of his pairs without one" (Themistocles–Camillus, Pyrrhus–Marius, Phocion–Cato the Younger, Alexander–Caesar; r2's "closes two of his own Lives that way, with a single contrast" is gone). R13 kept: the dictation is "a quarter of a century later", with no year and no place (r2 had "In 1876" and Hock Farm). The death at Hock Farm in June 1880 stays: it is CR-110 A1.5's, which settles research §C2's [V].
- **The canvass:** the gazette case is cut from the convention paragraph, since Elias's speech gives it ten lines later.
- **The first clause:** the beats are reordered so that *Print it.* and the clause sit together, and the scene closes on Manjirō's letter. Hikozō replaces the printer's boy: he did not sail when the brig took the others west, but came up to the works with Elias, to the school by day and the press after it. He carries the proof out and asks after his crewmates, and Elias tells him they were put ashore at Naha (L435). Manjirō's letter came back by Naha with the brig. The record's present now has CT-HECO, the build stops on the letter, and whereabouts pins Hikozō at Carquinez in 1853. Crewmates are not named (the review suggested Tora; that is our world's, at [S~]).
- Checks: outline OK, walk-ons OK, voice bands OK, POV punctuation clean, Chronicler audit clean.
- Reading copy r3: https://claude.ai/artifact/8wmC1JMDF66VnFrhza8QKg (Pacifica 1.1.5 · Chapter 26 · The Register (r3); doc 83d49957-5e29).

### Chapter 26, r3 → r4: the author's edits in the doc, and Genth (22 December 2026, 17:41)

- **Cut by the author:** `the-canvass` and `sutters-half-life`, "unnecessary and inimical to the plot's progression". The prose is in git at r3. Two scenes left, both Elias's, so the chapter's mode is pov.
- **Rewritten by the author in the yard:** the opening (Quiroz comes down with his spurs ringing); one paragraph for the convention, the Tuolumne delegate, the accession men and the summer's canvass; the register's purpose given with the line in the yard; the quarter's history moved to the moment Elias holds out the draft. "Don Elías" / "Señor Vance" cut. Carried in as written, except "Quiroz's came down" (a leftover from the edit) → "Quiroz came down".
- **Genth introduced** (the author's request): two paragraphs after the yard is set. From canon: the failed North Carolina mine, Philadelphia, the Republic's commissions, the 1851 terms, assistants of his own choosing, the laboratory moved to Carquinez in 1852 (CR-034 A9, A18). From his life: born 1820 in Hesse, Bunsen's assistant at Marburg until 1848 (Barker's memoir, National Academy, 1901). Invented: the underlined *whatever*, the note at the foot of his analyses, the balances carried ashore by himself.
- **Follow-through:** the C2 card, the archive slot and the two Sutter/register quotes in the finding aid are removed (the papers stay, canon's); section synopsis, brief §10 and chapter 30's note on the Tuolumne delegate updated; dateline is now "Sacramento and Carquinez".
- **For the author:** the delegate is again "Tuolumne", which both blind readers of r1 took for Fentress, Tuolumne's member in 1.1.4.

### Chapter 26, r4 → r5: the author's edits in the doc (22 December 2026, 18:05)

- The delegate is "a mining-county delegate" (canon's words, L391), so not Fentress.
- Genth's introduction tightened by the author: Hesse, the North Carolina mine and Philadelphia in one sentence, with Kohler sending him Sierra ore; the offer dated 'fifty-one.
- The office reworked by the author: *Print it* and the clause run straight on; Hikozō then comes in with the mail pouch and Manjirō's letter, gives the news of his crewmates himself, and takes the proof out. Elias tells him the letter is from a countryman. The letter is shorter and closes on Manjirō signing his own name (chapter 22's weigh slip).
- Suggested in the doc, waiting for the author: "silver mine" for "gold mine" (the Washington mine at Silver Hill was a silver and lead mine); cut the second account of the ore sent east (Kohler's is already there); cut "and the school had grown round it" (the school is built "around his benches" two paragraphs earlier).
- Author, 18:07: all three suggestions accepted (r6). **G3 passed** for chapter 26; on to chapter 27.

### Chapter 27, r1 → r2: Pass A, B1 and B2 (22 December 2026)

r1 drafted to the stubs, then the three fresh-context reviewers (Pass A with Victoria's voice sheet; `blind_packet.py 27`, both modes). Applied:
- **Who leads the mission** (left to Stage 3 by brief Q3): John Papa ʻĪʻī, her kahu from infancy and a privy councillor. Canon has the mission and not its leader. For the author.
- **Sixteen.** The errand is given (what California will put in writing before the king signs anything); Walker, the foreign minister and Kamāmalu are placed at first mention. The merchant gets one argument that stings (the sloop against a navy) and leaves before the clause is bargained (Pass A: an annexation man would not be let hear it). The clause answers her own first question: it is in his hand that the ship was to go, and no license for the islands without the king's leave. Elias's pencil stops: she has found the same hole Tumu found in the treaty of 1851 (B2). The French officer is "quite certain"; his little book is left unremarked beside Elias's pocketbook. Endings that explained themselves are cut (the seat, the beaten man, the breath on the glass).
- **The list.** Alvarado is named in the first sentence (all three readers stumbled on "his"). Endorsing is explained by Kohler. The panic is one paragraph. The faith of the depositors is at a carried bank, Lucas, Turner (Sherman's, chapter 29), not at a Republic's savings bank that does not exist. Elias gives a reason for "today" (CR-112: a Councillor's paper cannot be carried) and does not initial the sheet (the check is the staff's). The pears' moral is trimmed. The letter is addressed to the Council in his care; it closes on the name, not on a hand (chapters 24 and 25 close on hands). The handkerchief is no longer red (Lunde's, chapter 24).
- **Declined:** marking the three years' silence more plainly (it is the unsaid); cutting "forty" (Kohler's, the scene's one number); adding the word godfather (B2: "best left alone").
- **Invented:** the pears of San Juan and the old father; the clause's terms (two days, Lahaina); the officer's book. The French landing of 1849, her father at the fort and the broken calabashes are history's.
- **Lengths:** both run past the +20% band (about 1,480 against 1,200; about 1,290 against 1,000).
- Reading copy r2 for the author (G3): https://claude.ai/artifact/SsKbsTHvusgLWNsPtJ7C6K (doc f8c2b903-885f).

### Chapter 27, r2 → r3: the author's review (22 December 2026, 18:58)

- Elias's paused pencil is only what Victoria can see: "he stared at what he had written, his face gone still".
- "men whose children Don Juan had held" (the pronoun jumped from Elias to Alvarado); "The men Alvarado had signed for" just before it, so the name does not repeat.
- "the American fire companies"; "any banking house", so that "the houses at noon" is clear. The parade is history's (Sherman, Memoirs V) and is kept on purpose as a sign of how American the city still is.
- Author, 19:00: **G3 passed** for chapter 27 (r3). John Papa ʻĪʻī leads the mission of 1854: new to canon, for CR-108-R11.

### Chapter 28, r1 → r2: Pass A, B1 and B2 (22 December 2026)

r1 drafted to the stubs, then the three fresh-context reviewers. Applied:
- **Puʻuloa.** The article Elias pencilled in chapter 27 heads the treaty, unaltered, with the license clause. She answers with it: a ship can be asked to go, and a dockyard cannot; so he now asks for "a yard on the shore". Why the harbor ground may be let and this may not is said (the one is the king's). The twelve lands of ʻEwa are recited from the Honolulu side by an old chief. Alexander, now king, gives back his own line of 1849 (`lots-ride`, "Everybody knows where it is"), so `mahele-mirror` pays off in the mouth that planted it; Victoria's speech no longer says the same thing first. He hesitates before "the Crown's" (B2). What his face hides is no longer explained. Pronouns fixed ("the Superintendent had said"). ʻĪʻī's hands and "did not raise her voice" cut (chapter 27).
- **The stream.** The gray is the one that threw him in 1851 (chapter 27), kept for him ever since; what Lot never told him is *where*. Lot gives the reason for the ride and missed the council over the horse. "Not even a river" cut (it pointed at the Arkansas). Cut from about 1,130 words to about 1,010.
- **Kept against Pass A:** the ham, and the ending on the child's untranslated word (B2 laughed at the first and was relieved by the second).
- **Declined:** a trace of Alvarado's letter (B2 asked twice what became of it): `the-handbills`, next, has him at San Pablo.
- **Invented:** the old chief; the yard; that Wyllie put the talk into Hawaiian; the gray's habit of one place.
- **Lengths:** 1,340 against 1,200 (inside the band); about 1,010 against 700 (over it).
- Reading copy r2 for the author (G3): https://claude.ai/artifact/Pxy7dSA22kvGZrfF9ZkYgS (doc 8aef2502-bb3b).

### Chapter 28, r2 → r3: the author's review (22 December 2026, 20:53)

- ʻĪʻī, not Wyllie, puts the talk into Hawaiian: Wyllie never had the language. It squares with chapter 27 (it is speaking English to strangers that ʻĪʻī does not trust).
- "up his nose", since he had shut his mouth in time.
- Lot was seeing to "your horse" during the council because "I know my sister": he knew she would refuse. "She did" now answers "My sister told you no" directly.
- Author, 21:20: **G3 passed** for chapter 28 (r3); chapters 29–31 to be drafted in turn without waiting for each G3.

### Chapter 29, r1 → r2: Pass A, B1 and B2 (22 December 2026)

- **The handbills.** Glossed at first mention: the Confederation, the first treaty, the courtship (the handbills say it, and the Honolulu papers). 18 May added (the Plaza turns on it). The machine halved, since Sherman gives the same case better. The ruled line under the price is cut (no paper). Vallejo's first reason is entered in the finding aid as a quotation (his wording is ours).
- **The bank.** Elias is anchored by Sherman's breath in the first sentence. He says why he came here first. Sherman's fourth term is the one Victoria gave him in the fog ("goes when he asks"), and he knows it: the repeat both blind readers disliked is now a payoff, and the haggle over days is gone. L541 says the government has neither militia nor arms; the prose has Sherman say that the President has muskets and will not hand them to that roll (L538, R9). The *Lexington* clause with a hole in the fourth article is invented; Elias's drafting is L541's.
- **Benicia.** The call is bridged (Vallejo reads Sherman's four lines and signs). Marcus is Caleb's brother and his rise is given. Marcus on the firemen: "Those are the gentlemen who counted the votes."
- **The Plaza.** The Committee goes home because its sentries can count the boats. Someone shouts "Whose jury?" and Elias answers with the clerk's draw (L547's Registry Act). His argument is plainer. The crowd surges; one elected captain holds his own men. Those who go lay down their muskets (L544 has the companies go home on the thirtieth day; some go early here, on L547's "some of them go home feeling cheated").
- **Lengths:** about 730 / 1,080 / 1,020 / 900 against 550 / 800 / 750 / 500. All over the band; the Plaza by most.
- **For CR-108-R11:** L541's "and arms, and it has neither" against L538.
- Reading copy, chapter 29 r2: https://claude.ai/artifact/P9FSRAWxEfJvS2uUFjo2wi.

### Chapter 30, r1 → r2: Pass A, B1 and B2 (22 December 2026)

B2 was run with `--window 5`: the default window cuts chapter 25, and a section's reader summary is written only at its lock.
- **The toast.** The sentences that announced the love are cut ("He would know it anywhere…"); it ends on "he thought that he would know it again" and the hand that has not moved. Lamp moved (it contradicted *The surf*). Emma, the voyage and de la Guerra placed.
- **The surf.** The horse's secret squares with chapter 28 (the others were laughing too hard to hear). What the chant says is no longer paraphrased: "It is the same with rain." The treaty's own clause is their understanding ("When she's asked to" / "Nobody has asked her").
- **Why they followed.** Rebuilt on the papers: no count of votes, no innkeeper's book, no aphorism in the Chronicler's voice. The offices halved. It now ends on Caleb's letter, not on "Both observations are true" (B2: "left me with nothing"); the record allowed either. Caleb's approval of the thirty days is added to the finding aid with his sentence.
- **Rincon Hill.** Sherman gives his second reason ("you tried them"). The first condition is the one Elias would have asked for (L577). Sherman sees the quick answer and the hand in the coat. A bag with nothing in it from Honolulu.
- **Pua hau.** The song is named. Lunalilo and Lydia placed. The king has had a letter from Elias asking for her (new: canon has only "the king's answer is still no", L441, L424). "And would you ask him?" turns her own clause on her.
- **Kept against Pass A:** the late choirboy, the turtle, Ellen's sheets (B2 laughed at all three).
- **Lengths:** 1,100 / 920 / 620 / 1,050 / 750 against 850 / 700 / 600 / 600 / 500.
- Reading copy, chapter 30 r2: https://claude.ai/artifact/SiRie6SJ61vg7YFtXVWZiu.

### Chapter 31, r1 → r2: Pass A, B1 and B2 (22 December 2026)

B2 was run with `--window 6`.
- **The Edo report.** The interpreter's English ("exact, and there was no missionary in it") is now logged, through the Dutch interpreters' complaint; r1 had left it out and the link to `rincon-hill` hung on Naha alone. Cut: the mint-master's silence, who signed, "What else he may have seen he does not say" (a nudge at the unsaid). Missions narrowed to L445's treaty-protected ones. New in the finding aid: the watcher's first line, his query, the complaint, the shortening entries.
- **Kawaiahaʻo.** "He had none to give" became "He gave none" (he owns one farm; the unsaid). The king's reasons in three sentences (L426), and "I gave up an island in September" plants Kalama before the pali (B2). Dr. Judd's name is out (unexplained). Her lands: Huleʻia, Makaweli, Niumalu, Haʻikū and Kīpū are in her Māhele claim, LCA 7713.
- **Nuʻuanu.** Kalama lies behind them, not beyond the bay. The advice came "over the clerk's name", as all the Council's letters do; he no longer hides it on purpose (L579 has him give it as Chancellor). The license is the Republic's, on the form he drew. Cut: "listening for whether there was any more", which announced the third thing, and the verdict on what the promise would cost. The chant's rain gives its name and none of its words.
- **The Pájaro.** Squared with `la-brea`: Castro watched until it was light, not four hours; the north bank; "found" by the horse lines is gone. Alvarado never testified (chapter 20), so it is now conditional. Modesta speaks once. Victoria's March confinement is planted. Ends on "I shall not be wanting it", Modesta turning inside the speech.
- **Kanrin Maru.** Elias in the first sentence. Why he is not at Honolulu: Castro's burial at Carmel, then the Council that would not rise. Manjirō kept from him at Edo (L441). Ends on the engineer's pencil and the wharf's noise, not on the fare in his hand.
- **Kept against Pass A:** "a rock was an island"; the boy with the missing tooth, without the sentence that explained him.
- **Inventions for the author:** the king's tears; the list of her lands; the letter over the clerk's name; the fare repaid in the old weigh slip; Manjirō asked for by name at Edo; the guns and the eight pounds; the Council keeping him from the birth.
- **Lengths:** about 680 / 760 / 920 / 1,130 / 1,230 against 500 / 450 / 600 / 650 / 600. All over.
- **For CR-108-R11:** the Pájaro answer; Elias at San Francisco for the birth, and why.
- Reading copy, chapter 31 r2: https://claude.ai/artifact/KMSMiBP4VNCyS5VotRNK4Y.

### Chapter 28, r3 → r4: the author's request (22 December 2026, 23:51)

- More of Hawaii, the nature and the town, with period detail; the scene had been all fall. `the-stream` now rides out from the fish market by King Street, the taro at Nuʻuanu, Moanalua, the salt lake and the empty houses of 1853 to the third stream of ʻEwa. The fall is as approved. The lochs are a full paragraph. `puuloa` is untouched.
- The third stream is Kalauao, the land he lost with his finger in `puuloa`; the narration does not say so.
- The rain that lives at the head of Nuʻuanu is planted for `nuuanu` (chapter 31).
- Length: about 2,450 words against 1,010 in r3; target reset. No fresh-context review has been run on r4.

### Chapter 28, r4 → r5: the author's request (23 December 2026, 07:06)

- `puuloa` opens with Victoria crossing the palace yard, about 850 words before the coaling article; the council itself is unchanged but for the tomb's clause, which the crossing now carries. She tells her dead that there is nothing in the paper they would mind (Puʻuloa is not in it). The step carries the discovery that the house was built for her. The roll under his arm is planted. No fresh-context review has been run on r4 or r5.

### Chapter 29, r2 → r3: the author's outside review (23 December 2026, 11:54)

- The password is the river men's joke, not a precaution: Elias notes that every spy in San Francisco could have read it. The firemen cross on a bay schooner, not a lighter. "Seven months later" is "The next spring" ("late in 1855" to May 1856), and "by that spring" below it "by then". "Scannell's?" kept, as the review advised.

### Chapter 28, r5 → r6: B1 and B2 on the chapter with its two new passages (23 December 2026, asked for by the author)

- **Both readers:** no canon breach, no point-of-view leak, both scenes placed by their first sentence. B2: "the warmest chapter in some time"; lands on "It came to his belt."
- **Contradictions mended:** Lot is absent, so the chiefs had not "all come"; the big house is for company *now*; the chart is held by one hand, so the other can move; the gray's head was under water at belt depth; the road at Kalihi runs above the wash, since Elias will not put a mount into water; the wind comes across the road.
- **Bridged:** July is named on the first page; from May he waited for the chiefs of the other islands; he had not liked to be seen riding out to look at the lochs. Elias looks back once at the empty houses.
- **Cut (research on show, stacked similes):** the one algaroba's history, the numbered pieces from Boston, half of the French king, the bent coconuts, the cattle; the deck, the feathers, the bowl, the straws, and the guest's glass, which was Victoria's kind of simile and not his.
- **Left for the author, in passages he has approved:** ʻĪʻī's "did not trust his English in front of strangers", word for word from chapter 27; "There is no water there that is only water"; whether she minds that he asks it in the room; Alvarado's letter, which the chapter does not touch.

### Chapter 28, r6 → r7: three of the four points left open (the author, 23 December 2026, 12:00)

- ʻĪʻī's English is reworded, so chapter 27's phrase stands once. Victoria notices that he kept the harbor for the full council, and that he thinks it honest. At Moanalua an old man pats the gray twice and offers food (Alvarado's hand and his "always a place laid", chapter 27); neither Elias nor the narration names him. "There is no water there that is only water" stays.

### Chapter 30, r2 → r3: the author's outside review (23 December 2026, 12:01)

- The President comes out "less than a month after Benicia" (Benicia is late June, the signing 31 July, the crossing about two weeks; six weeks could not fit). The wind takes the hat while Elias is still folding the report into his coat; he has read it twice, on the wharf and coming up the hill.

### Chapters 28 (r8), 30 (r4) and 31 (r3): the author's edits and outside review (23 December 2026, 12:32)

- **28:** the author's own edits from the reading copy: five paragraph breaks; Mrs. Cooke is "her old schoolmistress". One repair of mine: "for that reason" stood after "It was July", and now follows the half hour it refers to.
- **30:** Hisa's report ends "The heat was judged by eye, which is not a measure" (the author's line), in place of "I was asked to write that it is known": self-contained, and no breach of the han's discipline.
- **31:** the officer with the little book is French (chapter 27); one mark, not two, on his fingers; the silence comes before Mr. Clark begins to read; Ii is made Tairō three days after Hotta's return (20th to 23rd of the 4th month, 1 to 4 June; research.md corrected). "Judged the heat" is cut from the watcher's entry, since the interpreter's own report now says that judging by eye is no measure.

- **Hisa's report again (12:35; ch. 30 r5, ch. 31 r4):** the author's new line, "The sand was washed twice, and the clay was not weighed before the firing", replaces the one about the heat: two facts and no maxim. With the maxim gone, the watcher's "judged the heat" is restored in chapter 31.
- **12:36, ch. 30 r6:** "the clay for the pot" (author), so that the clay is not taken for the tube.

### The four cross-chapter points, and G3 for chapters 28 to 31 (the author, 23 December 2026, 12:50)

- **28 r9:** the author's own two edits: "as if she had caught him at a cake"; the stream goes away "under some trees", without the sea.
- **31 r5:** the Bowditch is the 'fifty-nine, and Elias sent one by the brig that he never heard of again, so he did not leave the request of 1853 (chapter 26) unanswered for seven years; an 1859 printing by E. & G. W. Blunt exists [S~]. The mate picks Elias out at the gangway beside the two swords (no hat is ever established). "He tried the name twice, carefully", so that Kalauao's "He said it over until he had it" (chapter 28) stands alone.
- **30 r7:** two of the four "for some time" are gone (the beach, Hikozō and the signature).
- "After that you can proceed to the read-through": **G3 passed** for chapters 28, 29, 30 and 31. Stage 5 follows.

## Stage 5: the whole section (23 December 2026)

Scripts: outline 0 errors; canon lint clean; walk-ons 0 over; tics: no formula for `tics.toml`; finding-aid audit clean. Voice bands still out for Elias (mean 15.3 against 17–26) and the Chronicler (11.2% over forty words against 12–15%); Victoria is in. Three fresh readers: B2 over the section, Pass A over the section, the Chronicler's referee.

**Applied (fact, consistency, leaks):**
- 26 r7: the delegate lost one year's residence to the convention, not to Elias, who was not heard on it (L391).
- 27 r4: the list goes to the Sacramento houses at noon and to the city's by the night boat.
- 28 r10: Victoria tells the tomb that the ships are to go when they are asked (the two days are for leaving); she was six when the paint was wet (the house was begun in July 1844).
- 29 r4: Scannell is named in the handbills passage, so that the Plaza's "Scannell's?" has something behind it.
- 30 r8: "program"; David is twenty (born 16 November 1836); Ellen counts aloud.
- 31 r6: the island is given up in October (the advice left Monterey in late September); "missionaries", since "mission" is the embassy there; the gangway once. In the Edo report, cut as leaning on the affair: who came and went and at what hour, and the furnace drawn at the Tiger; "no missionary in it" was Elias's phrase (chapter 30) and is now the interpreters' own, "it came out of no book they knew"; the day's work, and the good many answered queries, had no paper.

**Overruled:** Coleman was president in 1851 (L535; *corrected 24 December: the reviewer was right, see below*); the white mark in `nuuanu` stays (the author aligned it, 12:32); the hats, "somebody" and "nobody" wait for the trimming pass; chapters 25 and 28 are not cut (B2's list), 28's length being the author's request.

**For the author:** (1) the king's hinge, "I have a son now"; (2) Victoria sent him to the old woman with the fan; (3) the courtship between chapters 29 and 30; (4) the thirtieth day, never seen to end (L544); (5) Sherman's conditions, listed in 29 and again in 30; (6) the three Chronicler passages tightened, "Both observations are true" out; (7) `the-bank` ends on Sherman's chin, not the folded paper (11 of 23 scenes end on a paper, pen or book).

**The author, 13:24: all seven, and Sherman's last condition rephrased.**
- Applied: "I have a son now" and Victoria's having sent him to the old woman (31 r7); the Honolulu papers and the thirtieth day (30 r9); `the-bank` ends on Sherman's chin (29 r5). Sherman's refusal now asks about the post in front of him ("if that's what you want an inspector for, say so"); "any time, ten years off" winked at the war to come.
- Laid in the reading copies as suggestions, not in the manuscript until he accepts them: nine in chapter 29 (`the-handbills`), seven in 30 (six in `why-they-followed`, and Sherman's first conditions as one paragraph of narration), four in 31 (`the-edo-report`; the fourth takes two of the treaty's four articles off the page, L445).
- For CR-108-R11: L554 has Vallejo "six weeks after Benicia" at the signing, where the page has less than a month; the Prince of Hawaii born by November 1858 (May 1858 in our world); the list of her lands, and that she sent Elias for it.

**The author's answers to the suggestions (13:37).** Accepted: all nine in chapter 29 (r6); six of seven in 30 (r10; "that ought to be beside them" stays); one of four in 31 (r8; the Dutch clause, "What the weighing bought" and the last two articles stay). He asked what California is to be taught: the smiths' laid steel and the carpenters' framing without nails, against the marine engine and the lathe. Invented within L445's "shipyard and foundry training runs both ways"; the framing looks to 1906 (L1522). For CR-108-R11.

- **G4 reading copy** (23 December 2026): https://claude.ai/artifact/69489nYVh2hiewg37ryiiw. Chapters 25–31 in one tab, the scene records in a second, the Chronicler's four passages alone in a third.

**The author, 17:36 (I-4's question Q8):** the Manjirō sentence in `kanrin-maru` may change (31 r9). It had Elias ask for him by name every week, against CR-099 B (he does not ask, to spare him the suspicion) and I-4, where he asks only Hisa, alone. Now: "When Elias was at Edo he had not asked for him once, and none of the officials had told him that he was there." Not "nobody": Hisa had.

**The author, 24 December 2026, 09:05 (after a blind reader on I-4):** the Manjirō sentence made exact (31 r10): "he had not once asked the officials for him, and none of them had told him that he was there." In I-4 he does ask Hisa, alone.

## G4: the outside review (23–24 December 2026)

- **The consent.** The review found the Confederation decided off the page. `the-articles` (Victoria, June 1856) is added to chapter 29 between `the-handbills` and `the-bank`. Its first version, a supper with a frantic Thorne, was dropped on the author's notes; the second is a live session over Article XIV, with the author's five cuts of 24 December.
- **For CR-108-R11:** the letter to Tahiti (March 1856); the ship article suspended in a Protector's year (nothing later turns on it); ʻĪʻī naming 31 July.
- **Too many perfect lines.** Roughed up in chapter 30, accepted by the author on 24 December: Vallejo's "present", David's "bad one", the king's "It has headings". In `the-bank`, the sentence that explained the echo of Victoria's clause is cut (blind reader; author, 24 December).
- **Reviews of `the-articles`** (Pass A, B1, B2, 24 December), applied: the king now says the day himself; Thorne names the Assembly's power to strike down a Protector's orders; the sloop's captain is "so pleased" when first mentioned, since her change of mind turns on it; Lot, who met the bark, tells the news; Monterey and ʻĪʻī are placed; pronouns; what others think is given as seen or said. Kept against a reviewer, by the author's word: "It would all have been voted", "which side of it she was on", her voice not steady, his going out by the front.
- B1's voyage objection (22 days, chapter 18) overruled: news of 22 May can reach Honolulu by about 5 June, and Elias lands in the third week of June after some sixteen days.

**The two loose facts (author, 24 December 2026).**
- **The Treaty of Monterey of 1850** stays in canon (L368) and is handed to 1.2.1 (`1.2.1-two-columns/notes.md`). It is not put back into chapter 25.
- **The stone jail** is the Republic's, under the Court and Amnesty Act of 1852, as chapter 25 and the Act's paper have it; the police rate is the city's ordinance. **For CR-108-R11,** one line: L547 (tagged CR-111; the plan's line 507 says the same, CR-111 itself does not) has the six serve "in the stone jail their own police rate built in 1852"; the Act built it. L386 and CR-109 D-13 already agree.

**The Chronicler read alone (author, 24 December 2026).** Reading copy: https://claude.ai/artifact/5qEgvQzAkY3Krsg5V1eVrr
- **Applied:** Coleman led the Committee of 1856, not that of 1851 (Brannan, then Payran, presided; Coleman sat on the executive); Harris's treaty exchanges coin "by weight" (its Article V); "the shogunate's interpreters"; "one of the citizens sworn in 1851".
- **For CR-108-R11,** one line: L535 (and the integration plan's line 483) calls Coleman "its president in 1851"; read "who sat on its executive in 1851".
- **Laid as suggestions in the reading copy,** for the author: the laborers "Chinese and Hawaiian"; the literary review's four passages, adapted. Not taken: "under a clear noon sky" and "in perfect order" for the hangings. Sherman's *Memoirs* give neither; his fine day, platoons and good order belong to the Sunday at the jail, which is where the suggestion puts the platoons.

**I-4 r12 and the Edo report (author, 24 December 2026, 16:18).** In I-4 Hisa no longer takes the tongs from the mint's man; in front of the officials she only interprets, and one word gets out before Elias has spoken (`CR-108-R12` revision 4, A3; on `manuscript/I-4-brief`). So the watcher "notes that on one night the interpreter was a word ahead of the Chancellor" (31 r12), for "judged the heat, and took up the tongs without asking the mint-master's leave". The scene record, the Chronicler's card and the finding aid follow. The brief's mentions of the tongs (C7, Q16) are superseded.

## Stage 6: the lock (author, 25 December 2026, 06:01)

"I think we're good to lock the chapters and move forward with the suggested procedure." **G4 passed.**

- **Locked:** chapters 25 (r5), 26 (r7), 27 (r4), 28 (r10), 29 (r9), 30 (r12) and 31 (r12), with the author's edits and the accepted Chronicler suggestions of 25 December (chapters 25, 29, 30 and 31; Coleman and Cora are no longer named).
- **Reader memory:** `manuscript/review/memory/digest/1.1.5-two-oceans.md`; the ledger runs through chapter 31. The summaries of 1.1.3 and 1.1.4 follow the Chronicler pass. The author reads them once.
- **Whereabouts:** Elias at San Francisco in March 1860.
- **Canon amendment:** `book-agent/revision/CR-108-R11.md`, A1–A15 and D-1 to D-5, for the author. It also carries the Chronicler pass over 1.1, and confirms the three marks that `CR-108-R12` left to this lock (its A3, A4 and A6).
- **Left for the merge with `manuscript/I-4-brief`:** `hisas-name` goes into I-4's record once this branch and that one are both on `main`.

**Resume here:** the author's decisions on CR-108-R11, then its integration and a PR to `main`. After 1.1.5 come I-3, I-4 (locked on its own branch) and section 1.2.1.

**06:34, after the lock:** a review of the reader summary (pasted by the author) found that the locked chapters never use the name Pacifica and never say who chose it. Canon gives the name (L549) and no author. Put to the author as CR-108-R11 D-6, with two suggestions in the G4 reading copy: a paragraph after the first of `the-toast` (chapter 30), and "Pacifica had sent its Chancellor" in `the-edo-report` (chapter 31). The chapters are unchanged until the author accepts. The summary and the ledger are corrected from the pages.

**06:42, the author:** "I approve both suggestions, however I think it would be inauspicious to tie the name up with the fact that people starved on the mission." The sentence on the starving crew is out; the rest is in chapter 30 (`the-toast`, r13) and chapter 31 (`the-edo-report`, r13), both still locked at 25 December. CR-108-R11 A16 and D-6; the summary and the ledger carry the name.

**Open questions put to the author at his request (06:42).** Facts the pages raise and neither they nor canon answer:
1. **The flag.** ʻĪʻī wants 31 July "so that these people would have to say aloud whose flag it was" (chapter 29). Chapter 30 shows no flag that day. Canon has "the Confederation's flag" by 1870 (L925) and never describes it; California's is Alvarado's red star on white.
2. **The wedding's rite.** Elias was baptized a Catholic in 1845 (chapter 9) and marries before a Protestant pastor (chapter 31). Neither canon nor the page remarks on it.
3. **The London debt.** Paid off in 1859 by canon (L486). The coupons run through chapters 14, 17, 18, 20 and 24, and the pages reach March 1860 without saying so.
4. **The son's name.** Kalanimoku (CR-098), born March 1860. The pages say only "a boy".
5. **I-3.** CR-110 D-23 leaves open how Peirce's interchapter earns its place. L506 puts the autumn journey to Nagasaki in canon and leaves its dangers OPEN; his coming west in the spring is PROPOSED. No chapter has named the Calculation Office.

**06:52, the author's answers:** D-1 to D-5 approved. (1) Two flags on the day of the signing; what Pacifica's own flag looks like is to be brainstormed, without the Union Jack (CR-108-R11 A17, D-7). (2) Castro remarks on the wedding in his last scene (A18). (3) The paid debt is mentioned in 1.2.1. (4) Kalanimoku is named in his first scene. (5) I-3's details stay for its brief. The texts for (1) and (2) wait as suggestions in the G4 reading copy; the chapters are unchanged. Points 3 to 5 are noted in the two `section.toml` files.

**07:01, the author on the flag:** "I like C because it's exotic and unusual yet easy to remember and it suits an ocean empire." C is the navigator's star: a white star of eight points on blue, a red star in the middle. Recorded in CR-108-R11 D-7; the finer points of the design and its first appearance are open.

**07:06, the author:** "Yes c2 looks better as well. I approve 2, 3 (all wording changes). Please integrate and open the pr."

- The flag is C2: one eight-pointed star in red, edged in white, on blue (CR-108-R11 A19).
- Chapter 30 (`the-toast`, the two flags) and chapter 31 (`the-pajaro`, Castro on the wedding) at r14; `locked` stays 25 December.
- CR-108-R11 integrated at revision 6. `manuscript/I-4-brief` (PR #116) is merged into this branch, so that the two pull requests cannot conflict; `hisas-name` now stands in I-4's `pays-off`.
- ʻĪʻī is CT-JOHN-PAPA-II in the scene records. In I-4's record, Ogura's particular is "scented oil and an umbrella", because silk belongs to the register's clerk in chapter 26.

**Resume here:** the brief for I-3 (Charles Peirce, Japan, 1856), then 1.2.1. For 1.2.1: the paid London debt, Kalanimoku's name in his first scene, who proposes the flag and where it is first seen.

**After the integration review (25 December):** three joins wait as suggestions in the G4 copy, and the locked chapters are unchanged until the author accepts them: "And in March you will be there," said Castro (31); "There was more noise by dark" (30); ʻĪʻī "pointed at the first staff and asked the President" (30).

**07:40, the author:** "I approve your edits. Please add them to the pr then merge 116 and 117." The three joins are in chapters 30 and 31 (r15); both stay locked at 25 December.
