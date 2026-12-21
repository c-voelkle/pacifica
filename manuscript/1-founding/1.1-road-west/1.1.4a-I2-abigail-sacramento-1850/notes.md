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

**Resume here:** apply Pass A and Pass B to I-2 r1, then the reading copy for the author's G3/G4 read (and his choice at the rail).
