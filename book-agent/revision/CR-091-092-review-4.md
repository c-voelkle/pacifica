# Fresh-context review 4: CR-091 revision 10 and CR-092 revision 13 (one-pass integration, narrow)

Reviewer read only the six files in `/tmp/review4/`. No web search was used. APPROVED items, including CR-091 Tensions 1–3, are judged on their merits. Where a finding touches an APPROVED item, it says so.

**Verdict:** one more revision. It is a light one: no blockers. Two should-fixes need one author choice each, and the rest is clean-up that can be done in a single pass before the integration branch.

The three mechanics that blocked review 3 now hold together across both CRs:
- the court is closed, and the gazette says "surrendered at the siding" without saying to whom;
- the false D9 withdrawal report is confirmed on the Foreign Secretary's minute, and the Office prints a false refusal;
- what Madsen will not read is Jack's false withdrawal entry, and the truth he holds back is Duarte's deed.

Both CRs agree on the following:
- Madsen's dates (b. 1854; 31 at Keelung, 50 at Unsan, 68 in January 1922, 78 in June 1932);
- Jack's school dates (school 1906–07, service 1907–09, officers' course 1909–10, commission 1910);
- Elena's ages (b. spring 1928; two in January 1931, three in autumn 1931, four in June 1932);
- Vishnevsky's arc;
- the source of Tate's copy;
- the registry count (408 + 10 + 1 = 419).

---

## Review-3 items: status

| Item | Status | Note |
|---|---|---|
| B1 public court | resolved | The court sits in closed session and the gazette prints only charge, verdict and sentence. Russia and Alash know; Pacifica hides its paper. Residue: M4, M11. |
| B2 instrument, approver, chain | resolved, with residue | Parts (1)–(4) are all present in A4.4 and the L1535 note. Residue: CR-091 D-12(3) still says the return is "required by CR-074 D9" (M4). Whether the Foreign Secretary knows is unstated (M10). New problem with the report's stated ground: S1. |
| B3 true names | resolved, with residue | Option (b): Duarte's deed plus the false withdrawal entry. CR-092 D-10 still says "adds no name to the Altai list", and D-11(4) still says "true names" (M3). |
| S1 stale CR-092 text | resolved, with residue | CR-092 status bullet 2 and the Canon-tensions footnote still say "CR-091 revision 9" (M4). |
| S2 Grebnev in stove-car | resolved | Vishnevsky is in the stove-car in A4.4 and C6. |
| S3 when Julian learns | resolved | The day after the handover, from Lee's report. He does not invoke it in the clemency cable. |
| S4 Jack's choice | partly | The Suzhou trap and the "anti-Gordon" reasoning are in A2 only. A2 cites A4.4 for them, but A4.4 (the governing text) has only "Jack blinks", and C6 has "Jack breaks". Both undercut "on purpose". *Fix:* move A2's four sentences ("When the 02:00 instruction comes … the anti-Gordon on purpose") into A4.4 "The choice, the court and the volley" in place of "Jack blinks". In C6, replace "Jack breaks". Keep "anti-Gordon" out of the storyline: Gordon is not in the cited canon. |
| S5 Lee and the lie | resolved | Lee lets the report stand and enters the 02:00 instruction in the sealed record. |
| S6 impact gaps | resolved | L1814 names Lee, L1848 has one man, L1533 is kept or rewritten, and L1526/L1546 are checked; AGENTS line 94 is listed. The L1814 note ("the clause … becomes that") should give the replacement sentence. |
| S7 copies, one term | partly | Copies resolved: Jack holds the original; Duarte's copy goes to Madsen; Tate's comes from the lodge. The term is not unified: see M3. |
| S8 trial knock-ons | resolved | Vishnevsky names nobody, the renewal is untouched, and Takahashi tells the Emperor only of an émigré. |
| S9 CR-074 additions | partly | Tension 1 covers venture-guard warrants and venture deeds, but not refusals entered as deeds (S2). |
| S10 vague B notes | resolved | A1 enters as two sentences; A2 stays reference. One sentence is wrong (M14). |
| S11 reading out set up | resolved in the CRs | Set up in CR-091 A5.1, set piece 8 and CR-092 A3.4. Storyline placement before 1922 is not given (M15). |
| M1 revision refs, 416 | resolved | |
| M2 ages | resolved | |
| M3 Madsen D4, Korea | resolved | Registry residue: M7. |
| M4 Jack's school split | resolved in CR-091 | CR-092 A3.4 still says "pupil of 1906–08" (M2). |
| M5 Keelung, Keawe | resolved | |
| M6 Jack's death place | partly | A2 and A5 say the Huludao yard, but the CT-MARCUS-III registry entry and D-8 still say "Huludao/Mukden". *Fix:* "in the Huludao yard". Why he is on the ballast is now answered. |
| M7 Feather River lesson | resolved | |
| M8 CER wording | resolved | |
| M9 what Hirohito is not told | resolved | |
| M10 sources | not done | Both items are flagged "to recheck" or "To do" but still open: Tokhtamyshev's birth year against the 1908 class, and the Wrangel/Rasputin passage. Do both before `historical_background.md`. |
| M11 named, not registered | resolved | |
| M12 Jack Vance name | n/a | Awareness only (APPROVED). |
| M13 `add_person` on existing IDs | not shown | `add_person` is still used for CT-VANCE-SURVEYOR and CT-MARCUS-III, and no `cr_facts.py preview` result is recorded. Confirm, or switch to change operations. |
| M14 order of events | resolved | A4.3 item 6. |

**Open from review 3:** 6 items. S4, S7, S9 and M6 are partly resolved; M10 and M13 are not done.

---

## Blockers

None.

## Should fix

**S1. CR-091 A4.4 ("The lie, and whose it is"), A2 ("The Fall"), D-15(2–3); CR-092 A3.4. The false report's ground publicly accuses Wrangel's court, and nothing in the text handles that.**
Under CR-074 D9, a withdrawal is lawful only if the captain was ordered to take part in killing prisoners or reprisals, or saw a commander kill men who had surrendered to him.
- When the board (judge included) confirms "withdrew; no surrender received", it implicitly finds that Wrangel's field court was such a killing. A4.4 itself says this is a question "only a court at home could settle".
- The finding then goes into the Office's tables as a refusal. It is also read aloud as Jack's deed ("withdrew his company under the Suzhou Article") at every county festival.
- The Wrangel who "tells no lie for Pacifica" is thus publicly accused by Pacifica, on the eve of Harbin and of the 1922 standing alliance (L1546), and Kutepov's officers would notice. A2's "keeps … the treaty out of the papers" does not cover this.

*Fix (author's choice):* either
- (a) D9 confirmations record only that "the captain acted within his authority", never a finding against the host; the tables print refusals by year and count only; and the roll entry names no ground. Say so in one sentence in A4.4 and in CR-092 A3.4. Or:
- (b) keep the implied accusation and give it one consequence: for example, Krivoshein's private protest, which Julian answers. That gives Wrangel's line "I promised you a court" a second edge.

**S2. CR-092 A3.4 ("The Sergeant's choice"), D-10, Tension 1; CR-091 A4.4. "A confirmed withdrawal is a deed on the roll" is a new rule that is not listed anywhere.**
Both CRs depend on the 1921 roll of deeds carrying "Captain Jack Vance, Altai siding, 1921: withdrew his company under the Suzhou Article". CR-074 D12 does not say that refusals are deeds. D-10 (the roll's layout) and D-13 (reading out) are marked PROPOSED, but this rule is not.

Relatedly, the drafts say "the Office's roll", "the Companies' roll of deeds" and "as the Office printed them" without fixing who keeps the roll. Under D2, the Companies Office keeps the rolls and the Office of Public Measures publishes the tables.

*Fix:*
- Add a PROPOSED particular under CR-092 D-13, or a Case B clause in Tension 1: "a withdrawal confirmed under the Suzhou Article is entered on the roll of deeds as the captain's deed". The Suzhou company of 1863 is the natural first entry.
- Write "the Companies Office's roll" throughout.

## Minor

- **M1. CR-092 A3.4 ("The reading").** The text says "Julian, Tate's floor-men and the veterans who know hear the meaning", but the night before Julian "leaves for the coast that night". *Fix:* drop Julian here, and add "Julian hears it by wire that evening."
- **M2. CR-092 A3.4 ("The Sergeant's choice").** "his own pupil of 1906–08" should read "of 1906–07 and 1909–10" (CR-091 A5.1).
- **M3. One term, both CRs.** Replace every variant with *the siding ledger* (or *Duarte's copy of the siding ledger*):
  - "unedited Siberian roll" (CR-092 status bullet 2 and set piece 3);
  - "Altai roll" (CR-092 A5.4 and set piece 7);
  - "true roll" (CR-092 A3.4 heading, D-9 and the PROPOSED line);
  - "unredacted ledger" (CR-091 D-8).

  In CR-092 D-11(4), replace "true names" with "the true deed". In D-10, delete "adds no name to the Altai list".
- **M4. Stale decision text.** Mark these "as amended by D-15":
  - CR-091 D-11 "the court's record is honest and silent on Pacifica's part" (the closed record holds Tokhtamyshev's words);
  - CR-091 D-12(3) "the false Companies Office return required by CR-074 D9".

  In CR-092 status bullet 2 and the Canon-tensions footnote, "CR-091 revision 9" should read "revision 10".
- **M5. CR-091 A2, A3.4, B L1848, C7, registry, D-8: "late May / June 1932" burial.** Jack dies during the rising (15 May or later), and a coffin from Huludao cannot reach California within May. *Fix:* "June 1932", as A5.1 already says.
- **M6. CR-091 A5.1 ("Childhood in Sanpete"): Black Hawk's ride.** The draft says "That summer he watches Black Hawk ride through the settlements". L654 puts the council in summer and the ride "that autumn". *Fix:* "That autumn".
- **M7. CR-091 Madsen's rank and stations.**
  - The CT-HYRUM-MADSEN registry entry reads "sergeant to Daniel Vance at Keelung (1885) and in Korea (1889–94), Borneo (1895–99)". This puts him with Daniel in Borneo, against A5.1 ("a different station"). *Fix:* "…in Korea (1889–94); in Borneo (1895–99) at another station".
  - At Keelung, A2 has Daniel serving *under* Madsen, while A5.1 says Madsen is "sergeant to" Daniel; later, Daniel is "his old officer". Say once that Daniel was a private under Madsen in 1885, and Madsen's officer from Korea on.
- **M8. CR-091 A5.1: Madsen's birth "winter 1854".** The age chain (31 in spring 1885, 68 in January 1922) needs January–March 1854. If Ephraim's fort went up in the winter of 1854–55, the chain breaks. *Fix:* "early 1854", and check the fort's date in `historical_background.md`.
- **M9. CR-091 A5.2 ("Harbin"): "In our timeline he writes *Argonauts* … published in Harbin in 1928".** Elsewhere "our history" means real history, where the book appeared in 1933. *Fix:* "In the story he writes…".
- **M10. CR-091 A4.4 ("The lie, and whose it is"): the Foreign Secretary.** The board is "deceived", but the minute is the Foreign Secretary's own. Say whether he knows. If he does, he is a knowing party, and Victoria's charge or Madsen's "You knew" can include him.
- **M11. CR-091 A4.4 ("What is known…"): Pacifica's paper is called "the only proof".** The closed-session stenographic record also proves the surrender, Tokhtamyshev's "swore his *ant* to a Pacifican" included. *Fix:* add "Wrangel seals the court's record, a courtesy to his guarantor", or drop "only".
- **M12. CR-091 A4.4 ("Victoria's 1921 renunciation"): one scene where L1535 has two.** Jack's confession and Victoria's confrontation with Julian are merged ("She hands … back across the table"). Say whether Jack is in the room when Julian raises the 1904 roll. Prefer two scenes: confession, then confrontation, with the papers handed back to Jack afterwards.
- **M13. CR-091 A5.2 ("May 1932"): the trial of the pass-givers.** "Tries its men of 15 May in its own courts (CR-090)" folds the Manchurian pass-givers into CR-090's settled courts (Yokosuka, First Division, Tokyo District Court). *Fix:* "tries the officers who gave the pass alongside the men of 15 May", or name their court as PROPOSED.
- **M14. CR-092 B (A1 sentence at L869): "Sherman, who passed every examination" is unsupported.** A1 says he *examines* every commission. *Fix:* "Sherman, who examines every commission and was never under fire in Pacifica's service…".
- **M15. Both B sections: where the custom of reading out enters the storyline.** Neither says. Put one PROPOSED sentence at L1005, after the roll of deeds, so the 1922 reading pays off something the reader has already seen.
- **M16. Smaller wording fixes.**
  - Calamba comrade, cause of the silence: CR-092 A4.3 says "the Altai rumours", A3.4 says "what was read at Sacramento". Use one.
  - CR-091 A4.4 "Julian approves knowing by then what he did not know at Harbin": write "…when he gave the Harbin mandate", since the signature comes after.
  - CR-091 A2 "resigns his Russian-line post in quiet disgrace": publicly the roll honours him, so write "resigns quietly; the disgrace is known only to those who know".
  - CR-091 A5.1 "the man who would not read false names": write "a false deed".

---

## Literary notes (new passages only)

- **Madsen.** The Black Hawk safe conduct (L654) as the root of his white-flag teaching is the best addition: it makes "Don't lend it to anybody" Deseret's lesson, not the author's. The temple-records ending is apt.
  - The seven sayings read as a catalogue. In the storyline keep one or two ("Tired is a rumour your legs start" and the horse/diploma line), and let the Madsen mile carry the energy.
  - His creed works against his own gesture: for a man who keeps the roll of the dead "for heaven", placing a living man among the dead is near-sacrilege, even if every word is true. Give him one beat that knows it: a pause before Kahale's name, or the resignation framed as penance as well as protest. That turns a clever gesture into a costly one.
- **Vishnevsky.** "The Man Who Was Right" earns him. "Yes", the pistol laid down and the request for a court make a fine rhyme with the Altai. One line is missing: why Jack, and not Lee or Julian, whom he cannot reach? For example: "Your word was the one he took." That keeps him sceptical and exact rather than an instrument of the Restoration.
- **The Sacramento reading.** Turning the page at the Altai, with only those holding the printed roll hearing the gap, is the strongest moment in either CR. Leave it as written; do not explain it further in the storyline.
- **The kitchen table.** Paz turning Donner on Daniel gives his silence a second meaning; the "thirty-four years" is exact. "Part of his silence is for himself" is the narrator explaining. Replace it with one gesture, such as Daniel getting up, going to the door, and not going out.
- **Victoria's answer.** The gist is APPROVED. "Earn your Field" puts the CR's capitalised vocabulary into her mouth and only concedes the rhyme. Something like *"What was I to do? It was the only way they would let you stand under fire as yourself"* keeps the meaning. If the author wants her to land a blow, she can draw the distinction herself in one more clause: her roll hid a living boy who did his duty, his hides fourteen men who trusted Pacifica's word. That would also sharpen Julian's silence after it.

## Integration readiness

Both CRs can go in one pass once S1 and S2 are decided and the minors are applied. Before the pass:
- settle CR-092 Tension 1 (Case A or B);
- confirm M13 of review 3 with `cr_facts.py preview`;
- do the two source rechecks (review-3 M10);
- keep the PROPOSED particulars under local labels: CR-091 D-11 and D-13, Duarte's lodge, CR-092 D-9, D-10 and D-13, and Keawe's 1917 action.

No protected intent is touched: Noe's death stays unproved; Julian is never President; there is no throne abeyance and no extermination.

## Questions for the author

1. **S1.** Does the board's confirmation say nothing about Wrangel's court (a), or does Pacifica's false refusal implicitly accuse Wrangel, with a consequence (b)?
2. **S2.** Is a confirmed Suzhou-Article withdrawal entered on the roll of deeds as the captain's deed (PROPOSED new rule)?
3. **CR-092 Tension 1.** Case A (Kahale's deed read from the venture's own record) or Case B (venture deeds on the Act's roll)?
4. **M10.** Does the Foreign Secretary who writes the minute know the truth?
