# Fresh-context review 3 — CR-091 revision 9 and CR-092 revision 12 (one-pass integration)

Reviewer read only the five files in `/tmp/review-bundle/`. No web search was used. Approved Canon tensions (CR-091 T1–T3) are judged on their merits, not treated as regressions. Where a finding touches an APPROVED item, it says so.

**Verdict:** one more revision.

The shape works and both CRs agree on most shared facts: the Altai siding, Madsen's dates (b. c.1854, 50 at Unsan, Jack's instructor 1906–08), Duarte as Jack's sapper who pulled the north-culvert charges, Jack signing and Julian approving, the Field-stamp wording in CR-091 A1.2 and CR-092 A1, and the registry count (408 + 10 + 1 = 419). Three gaps in the mechanics would make the integrated storyline say things that cannot all be true: B1 to B3 below.

---

## Blockers

**B1. CR-091 A4.4 ("The choice, the court and the volley"), D-11; CR-092 A3. The court is public, so the cover-up cannot hold.**
The field court-martial sits "with counsel, a stenographer and Wrangel's government gazette printing the proceedings". Pepelyaev pleads Julian's 1918 pledge, and Tokhtamyshev says he "swore his *ant* to a Pacifican". In the same paragraph, the court's record "says only that the accused were taken into federal custody at the siding" and Wrangel "publishes nothing of its part". Both cannot be true. Six hundred internees (Grebnev among them) and Yermekov, sitting beside Bukeikhanov in rump Alash, also know that they surrendered to a Pacific Company. The British consul at Tomsk is already counting reels (L1541). The Office's printed "prisoners received by Pacifican forces: none" (L1537) could then be refuted by anyone who reads the gazette. That leaves no Altai "secret" to withhold from Hirohito (L1537, L2063) or for the Crown to seal until its records open (CR-092 A3.4, "What becomes of the two rolls").
*Fix:* pick one model and write it into A4.4, D-11 and the L1533–L1537 impact note. Either:
- (a) the gazette prints only the charge, the verdict and the sentence; Tokhtamyshev's words to the Pacifican are heard in closed session; and the record says "surrendered at the siding" without saying to whom; or
- (b) Russia and Alash know, and what Pacifica hides is its own paper: Jack's signed safe-conduct, Lee's 02:00 wire, and a return the Office printed and the Crown approved. Foreign accounts are then deniable "Alash propaganda". Say what Yermekov does with his knowledge.

**B2. CR-091 A2 ("The Fall"), A4.4 ("The 02:00 wire" and "The lie, and whose it is"), D-12(3); CR-074 D2, D3, D9, D13. The legal instrument, the signer, the approver and the chain of command are wrong or unstated.**
- *Which return.* CR-074 D9 requires a report "within a month" only from a captain who **withdraws**, and "the Office confirms or reverses the withdrawal". Jack obeyed, so no D9 report is "required of him". The CR's wording ("stood aside; no surrender received") only works if the return is a **false D9 withdrawal report**. That is a good mechanism, but the CR never says so.
- *Who approves.* Under D9 the Companies Office's board confirms the report. Under D2 that board is the Foreign Secretary's delegate, the inland command's commander, a judge of the Court of the Realm and the Land Fund's commissioner. Canon has "Julian approves" (L1535), but no channel is given for how a Sovereign approves a Companies Office return. Is the board deceived, or is it complicit, judge included?
- *What the Office prints.* D2's printed tables have no "prisoners received" column. They do have "refusals", which is where a false withdrawal would show.
- *Whose order.* Jack's company serves under a capitulation (D3) with the Siberian government, which since the Tomsk vote is a land of Wrangel's federation. Lee commands an act-of-state corps (D13: "a company is never a disguise for one"). As written, a Pacifican General Staff officer gives a direct order to a company under capitulation. State whose order Jack legally obeys. One option: the host's custody demand, passed on by the movement board with Lee's instruction attached.

*Fix:* in A4.4, state that (1) Jack files a false D9 withdrawal report; (2) the Companies Office board confirms it on a minute from the Foreign Secretary, and Julian's written approval is that minute (name who on the board knows); (3) the Office's tables print a false "refusal"; (4) the command chain is as above. Carry the same wording into D-12(3), the L1535 impact note and CR-092 A3.4 ("You knew that when you put your name to it").

**B3. CR-092 A3.4 ("The courier and the true roll", "The Sergeant's choice", "The reading"), D-9, D-10; CR-091 A5.1 (January 1922). The "true names" are never defined.**
The climax rests on Madsen choosing between "the names as the Office printed them" and "the true names". But no Pacifican is said to die at the siding, and what was falsified is a surrender received, not a death. So the year's dead "as the Office printed them" are not false. Madsen's near-blasphemy dilemma (CR-091 A5.1, "Faith, temperament & voice") never engages, and "If I read the true names, they try Dan Vance's boy" has no content. D-10 also mentions an "Altai list" in the year's dead that nothing else establishes.
*Fix:* say what the true siding ledger holds and how it would enter a roll of deeds. Two options:
- (a) The roll of deeds reads, among the year's dead, men who died after surrendering to a company's word. This would be a PROPOSED custom with a Suzhou precedent. The true roll then adds Pepelyaev, Tokhtamyshev and the twelve, and Madsen omits them.
- (b) The true roll carries a deed of the living, such as "Corporal Ignacio Duarte, Altai siding, 1921: drew the charges under his captain's word". Reading it would prove a surrender was received. Madsen leaves it out and reads Kahale's deed instead.

Option (b) makes Duarte the hinge and fits D-10's rule that "an entry says what a man did". Align CR-091 A5.1 and A5.3, CR-092 A3.4 and set piece 3, and both CRs' D-tables.

---

## Should fix

**S1. CR-092: stale text from before the tightening still sits in approved places.**
- Status bullet 1 says the Field stamp includes "(including combat command)" and "frontier command before witnesses".
- A1's opening paragraph says "under fire, hardship, or frontier command".
- The Standalone merge check (line 9) still says the CR merges "either before or after" the companion and leaves OPEN-018-18 and CR-074 D-14 open.
- The italic note at the head of A3 still calls A3 event-agnostic, yet A3.4 names Jack, Duarte, the culvert and Wrangel.
- D-3 still lists "Sherman (early two-stamp bridge)", against D-12.
- D-4 still says "Keep A3 agnostic", against D-11.

Mark each "as amended by D-11/D-12" or rewrite it. Note that CR-092 now cannot integrate alone: it cites `CT-HYRUM-MADSEN`, which only CR-091 registers.

**S2. CR-091 A4.4 ("The safe-conduct broken") and set piece C6: Grebnev is missing from the stove-car.**
A5.2 cites A4.4 for Grebnev telling Pepelyaev not to trust the Californian, and Jack's last words in 1932 ("You told him not to trust me") depend on that moment. But A4.4 and C6 mention only "mutinous captains". Name Grebnev in both and give him the line.

**S3. CR-091 A4.3.5, A4.4, D-11: when does Julian learn of the safe-conduct?**
He cables Wrangel for clemency within two days. Does he know by then that the men surrendered to a Pacifican's word, and if so, does he invoke it? This decides how guilty Julian is in Victoria's charge, in "knowing by then what he did not know at Harbin", and in Madsen's "You knew that". State the moment he learns.

**S4. CR-091 A2 ("The Fall"), A4.4 ("Jack blinks"): Jack's own choice is unwritten.**
D9 gives him a lawful exit: withdraw his company. Withdrawal would save his name but not the men, since the gendarmerie takes them either way. That trap is the strongest version of the scene, and the CR does not use it. Say why the hot-blooded captain of A2 stays and hands them over rather than walking out like the 1863 Suzhou company. Say also why he then signs a false return: orders, his men, Harbin, or fear of the dock.

**S5. CR-091 A3.4, A4.4: Lee and the lie.**
"The decision is his own, and he never pretends otherwise" does not fit with a return that erases his 02:00 order. Does Lee know of the false return and let it stand? Victoria's charge falls entirely on Julian, and Lee keeps the key to 1932 at no cost (D-5, APPROVED). Give him one stated position on the return, for example that he enters his order honestly in the General Staff's sealed record, as he enters Szilárd's dissent.

**S6. CR-091 B (impact notes) has gaps.**
- L1814: the note removes "the foster brother" but does not name the new partner (Lee, per A3.4). The clause "whose falsified Altai report he once challenged" no longer fits, because Jack signed the report.
- L1848: the note keeps "men avenging his wrong", but A2 has one man.
- L1533's APPROVED CR-040 R10 sentences ("Red remnants…", "Some of the dead are Siberians Julian promised a country") need an explicit keep/rewrite.
- L1546 ("the Altai has shown what follows") and L1526 ("as she will keep the Altai") need a check.
- AGENTS.md line 94 ("Vance's stand is on the Volga bridge") is missing from the AGENTS update list.

**S7. Copies of the true record, in both CRs.**
- Jack holds the original: given to Victoria, handed back, shipped to the Chronicler in 1932.
- Duarte holds a copy, which Madsen keeps and bequeaths.
- Tate holds an "unauthenticated copy" from an unstated source, which the 1928 call (CR-092 set piece 7) depends on. Say where it came from.

The record is also called "siding ledger", "Altai roll", "true roll" and "unredacted siding record". Use one term.

**S8. CR-091 A5.2 ("May 1932"): Grebnev's public Mukden trial in summer 1932.**
The trial runs alongside the Hayama renewal and the Thalassia exchange on 1 August (AGENTS L68). Decide whether Grebnev names his Restoration paymasters, and what that does to the renewal and to Hirohito. This is currently an unexamined knock-on.

**S9. CR-092 A4.3 ("An airtight cover…"): Canon tensions says "none", but A4.3 amends CR-074.**
It "clarifies" CR-074 F4/F8 so that venture-guard duty counts toward warrants, and it puts a D11 venture deed on the Act's roll of deeds (D12). Both are additions to approved CR-074. List them as a decision or a tension.

**S10. CR-092 B, A1 and A2 notes are too vague to integrate.**
"Weave in" the vocabulary at nine lines, and "anchor the 2×2 compass" across thirteen lines, risks prose that reads as an edit memo, which AGENTS forbids (Canonical read order 1). Either give the exact sentence-level insertions, or keep A2 as in-CR reference like A5 and integrate only A1's vocabulary and A3/A4.

**S11. CR-092 A3.4 ("The reading"): the coded gesture needs a custom set up in advance.**
"Those who know hear that the stamp is dead" depends on the veterans knowing a convention that does not exist yet: a living man's deed read among the dead means he is disowned. Establish it once beforehand, for instance at Unsan, at Sacramento in CR-091 set piece 8, or in CR-074 D12 practice. Otherwise the climax reads as the author's private code.

---

## Minor / polish

- **M1.** CR-091's Status, Standalone merge check and B checklist still say "CR-092 revision 11". It is revision 12. CR-091's D-10 bullet in the header still says "408 -> 416".
- **M2.** Age slips:
  - Elena is "three" both in January 1931 and at the June 1932 funeral. Born 1928, she cannot be three at both. Make her two at Vera's death or four at the funeral.
  - Soledad "holds baby Jack in the aftermath of Donner Pass" (October 1887), but Jack is born in 1888.
  - Daniel marries after "twenty-seven years" in 1886; born c.1858, he is twenty-eight.
- **M3.** Madsen:
  - He first engages in 1885 at about 31 and re-engages under the Act in 1888 at 34. He needs the same prior-service clearance of D4 that Daniel gets.
  - CR-091 A5.1's heading says "Keelung, Korea and Borneo", but no Korea service is given. CR-092 A4.3 calls him a "Keelung and Borneo veteran". Decide whether he was in Korea with Daniel in 1889–94.
- **M4.** Jack at "the Sacramento school (1906–08)" against D5 (one year) and D8 (officers' course plus two years' service before a commission). Give the split.
- **M5.** CR-092 A1's apex gives Soberanes "naval combat command at … Keelung", but CR-074 C5 makes Keelung neutral and the Pacifican company "holds no line the French attack". Drop Keelung. Set piece 1's "Keelung/Korea scar" has the same problem. Under the tightened rule, Keawe's "1915–18 convoys" needs an action under fire.
- **M6.** Jack's place of death is given variously as "on the Mukden line", the Huludao switchyard ("the same ballast"), "Huludao/Mukden", and "coffin comes home from Huludao". Pick one. Say why he is on the ballast in May 1932, seven months after the stand.
- **M7.** CR-091 A3.1: Lee's lesson from the Feather River ("when state order collapses, … families … burn first") reverses L924. There the Confederal Court convicted the rioters, restored the families and no one was killed. Make the lesson "only the Realm's order saved them", which fits a Bench creed better.
- **M8.** CR-091 A3.3 ("A Californian outsider in Manchuria"): Lee "wins cooperation on the Chinese Eastern Railway" sits oddly with L794 (the line under Japanese control) and L1448 (a Chinese brigade guards the CER). Reword to the Huludao–Mukden corridor or the guard brigade.
- **M9.** L1537 / CR-091 A4.4: with no Japanese dead, say what is withheld from Hirohito now. Perhaps that Lee's wire cited the Japanese advance as the lever.
- **M10.** Sources:
  - Tokhtamyshev, born c.1885, "graduated in the same class as Pepelyaev (b. 1891), 1908". Graduating cadet corps at 23 is unusual; recheck the birth year.
  - The Wrangel/Rasputin remark rests on Spartacus Educational. Find the memoir passage before it goes into `historical_background.md`.
- **M11.** Say "named, not registered" for Elena and the Calamba comrade, as for Duarte.
- **M12.** "Jack Vance" is also the San Francisco-born science-fiction writer (1916–2013). D-4 is APPROVED; flagged only so the author is aware.
- **M13.** CR-091 Fact changes: `add_person` is used for the existing IDs `CT-VANCE-SURVEYOR` and `CT-MARCUS-III`, whose registry birth changes c.1880 → c.1888. Confirm with `cr_facts.py preview` that neither is already tracked; if one is, a change operation is needed.
- **M14.** CR-091 A4.4 and L1535 order: siding (spring) → false return (within a month) → Julian's approval → Harbin signature. L1535's "to protect the approaching treaty" requires this order. State it once.

---

## Literary notes

**What works:**
- Tokhtamyshev's "Did your grandfather do it this way?"
- Wrangel's "I promised you a court, not a pardon", which keeps Wrangel honourable and puts the failure on Julian ("took Wrangel's honour for mercy").
- Victoria's "These are yours to carry".
- Madsen's "Don't lend it to anybody", planted in 1907 and paid off at the siding.
- Grebnev's single "Yes", and his asking for a court, which echoes the Altai.
- Julian's "I asked Wrangel for a court. He gave me one", which answers the question he is not asked.
- Paz is genuinely distinct from the institutional women.
- Duarte earns his place in one act: pulling the charges because his captain gave his word.
- Madsen earns his place by joining three Vance generations to Julian.
- Grebnev earns his place as "the man who was right".

**What would make it stronger:**
- **Daniel's silence is unexamined.** He has kept the Donner lie for peace since 1887 (L959), and he condemns Jack for a lie told for peace. Let the kitchen table know it. Jack can throw Donner back at him, or Daniel's silence can be partly self-judgment. Either is far stronger than plain disapproval.
- **Victoria also falsified a roll.** In 1904 she put a false name and age on a public muster roll (CR-092 A4.3). Her 1921 charge and her "Haunted by … Donner" (CR-091 A4.4) should know this, or Julian should be able to say it.
- **Jack should be the anti-Gordon on purpose.** The Suzhou company of 1863 walked out; Jack does not. Make the Suzhou precedent present in his head at 02:00 (S4).
- **Too many coincidences.** Madsen is at Keelung, Jambongan, Unsan and Sacramento; Lee meets Daniel at Huludao; Grebnev is at Perm, the Altai and Mukden. Cut one link, for example Madsen at Jambongan.
- **Narrator verdicts and hero adjectives.** "Proven tragically right", "her 1921 terror tragically vindicated", Lee "devastatingly composed … undeniably magnetic … sex symbol". Lee's presence and the film cameo are APPROVED. In the storyline keep the cameo to one sentence and let the 1932 graveside image stand without a verdict.
- **Too many retellings.** The Altai is told three times in CR-091 (A2, A4.4, C6) and Unsan three times in CR-092 (A4.3, A4.4.1, C5). Small drifts between versions are where integration errors come from. Mark A4.4 and A4.3 as the governing texts.
- **The Lee–Jack bond is asserted, not built.** "Ten years of ruined private trust" has no shared scene before 1921. One brief meeting at Huludao in 1910–12, or a recommendation, would give 1931 weight.

---

## Questions for the author

1. **How public is the Altai (B1)?** Either (a) the gazette prints only the verdict and Pacifica's part stays out of the record, or (b) Russia and Alash know, and what is secret is Pacifica's paper.
2. **The false return (B2):** is it a false D9 withdrawal report confirmed by the Companies Office board? Who on that board knows, including its judge of the Court of the Realm? And is Julian's "approval" a Foreign Secretary's minute?
3. **What would the true roll have read at Sacramento (B3)?** The names of the fourteen among the dead, or Duarte's deed among the living?
4. **Does Julian know of the safe-conduct when he cables for clemency (S3)?** If he does, does he invoke it?
5. **Lee and the lie (S5):** does Lee know of and accept the false return, and does he pay any cost for it?
6. **Grebnev's trial (S8):** does Grebnev name his Restoration paymasters, and does that touch the August 1932 renewal?
