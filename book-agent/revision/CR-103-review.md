# CR-103 — fresh-context review (revision 3)

**Reviewer:** fresh context, 5 December 2026. Read: `AGENTS.md`, `CR-103.md` (rev 3, incl. `## Canon tensions` = "none"), storyline L1314, L1321, L1387, L1390, L1396, L1407, L1411, L1413, L1447, L1488, L1570–1577, L1599, L1733, L1897, L2061, L2073 (L1593 is a bare comment line; the draft does not cite it or L1577); registry/bible entries for CT-KAIULANI, CT-KIYOSHI, CT-JULIAN, CT-SAIONJI, CT-KURODA-KIYOTSUNA, CT-CHIYO, CT-UEHARA-HISA, CT-KAIULANI-CLEGHORN; ledger `C-1915-DEMANDS`; targeted searches in CR-026, CR-040, CR-081 (outline, grain review), CR-082, CR-088, CR-090, CR-092, CR-094. `preflight.py --draft` exits 0 (0 errors, 0 warnings). Line numbers below are CR-103.md lines.

**Checks that pass:** both `C-1915-DEMANDS` sentences survive verbatim in A6 (checked by string match); no Belbin code or role name appears in A6 or in the drafted prose of `C`; protected intent untouched (Noe, President, abeyance, extermination); Uehara Hisa's 1907 audience stays unrecorded; cross-references `A2c`, `A3` wounds 1–4, Room numbers, `C` item 6 and `A4` item 2 all resolve.

## Blockers

**B1. The "co-guarantee" is a new guarantee of the Realm with no Senate consent and no ledger row.**
- *Where:* A2 Move 3 (L98), Room 3 (L134), A3 wound 2 (L152), A6 (L180, "treaties Japan never asked it to guarantee"), E (L228).
- *Problem:* Victoria offers the co-guarantee at the cabinet table on her own judgement ("She offers it anyway"). Under canon a guarantee of the Realm needs two-thirds of the Senate, and an envoy cannot give one. The draft also never says what is guaranteed, or to whom. `E` adds only `cr` and a condition, so the new obligation is not in the ledger.
- *Evidence:* L1733: "a treaty or a guarantee of the Realm needs the consent of two-thirds of the Senate". AGENTS.md: a change that "creates … a guarantee" must update `ledger.toml`. The ledger `owes` for PAC lists only "an effective 5 per cent from the tariff revision of 1918".
- *Fix (choose one):*
  - (a) Define it, for example "Pacifica guarantees to Japan China's performance of the Manchurian commercial articles, under China's law and police". Make Julian's brief authorize Victoria to offer it subject to consent. Add the Senate's two-thirds vote in May 1915 before the 25 May signing. Add an `owes` row (PAC → JP) with a quote in A6.
  - (b) Drop "guarantee". The unasked favour becomes Pacifica's signature and joint tariff undertaking beside Japan's, which is already canon, made more pointed by her choice to offer it. Rewrite wound 2 and the A6 sentence to match.

**B2. A6 labels unapproved details APPROVED.**
- *Where:* A6 (L180). Decisions L249–270: "details PROPOSED" for D-10 to D-17, and all of D-1 to D-9 are PROPOSED.
- *Problem:* The author approved the direction only. A6 puts these under `[APPROVED — …, CR-103]`: the forgery line, Hioki's cable, Yuan's stall, the pamphlet sentence, Saionji's message, Katō's mistaken belief and the "What galls most" sentence. That breaks AGENTS.md: "Preserve APPROVED, PROPOSED, OPEN and MODEL distinctions" and "Do not mistake an editorial proposal … for author-approved canon".
- *Fix:* Before integration, get the author's word on the details, or move each detail sentence into a `[PROPOSED — CR-103]` span. Update the header (L4, L8) and the Decisions statuses to match.

**B3. Victoria's "blind errand" contradicts canon on what she knows about the tables.**
- *Where:* A1 (L54), Move 1 item 3 (L83), Room 2 (L128), A4 item 2 (L160), and the audition in `C` item 3 (L206): "she did not cite a table from San Francisco—she did not know there was one."
- *Problem:* Victoria wrote the rule behind the tables. She read the 1910 table with Julian and quarrelled over it, and its 1920 crossing was five years off in 1915. The tables are public. "She did not know there was one" is false. A sufficer who reads her son's figures as a target would at least suspect why he wants Manchuria's farm land kept Chinese.
- *Evidence:*
  - L1066: "From 1890 every treaty, loan, lease and holding abroad goes to the cabinet with two figures beside its price … Under Victoria the figures are read as a limit."
  - L1390: "The table of 1910 … moves the crossing back, and mother and son read it together and quarrel over its century … It puts the crossing in 1920."
  - CR-081 grain review S1: "She is outside the cabinet after 1907, and the tables are public (CR-082 B6), so she could work it out."
- *Fix:* Keep L1413's "Victoria is not told its reason". Make the blindness her choice: she is not told, she does not ask, and she argues the clause from her own conviction. Her journal records the question she did not put (A4b already half has this). In 1921 the minutes confirm what she declined to know, rather than reveal it. Cut "she did not know there was one" from the audition. If the author prefers a Victoria who truly cannot guess, list it under `## Canon tensions` against L1390.

## Should fix

**S1. The Diet does not sit in late March or April 1915.**
- *Where:* A2c item 3 (L142): "In the Diet's first sitting after the election".
- *Problem:* The Diet was dissolved on 25 December 1914. The new Diet's special session opened only in late May 1915 (36th Diet, May–June). Within two days of Room 1, about 28 March, there is no sitting.
- *Fix:* Katō makes the argument at a Dōshikai meeting and in an interview with the party press, or in a statement to the Peers' foreign-affairs group. Keep "a good argument, and a true one".

**S2. The forgery line contradicts Katō's own words in Room 1 and Tokyo's February position.**
- *Where:* A2c item 1 (L140), A6 (L180, "call the Peking text a Chinese forgery").
- *Problem:* In Room 1 Katō tells Victoria that Group V exists as *kibō jōkō*. Historically Tokyo had admitted the articles to London and Washington as "wishes" by late February. Calling them a fabrication in late March would be refuted by Japan's own notes. Katō is drawn as the ablest man in the cabinet and would not use a line that easy to break. The record also shows denial and minimizing in February, not a claim of outright "invention".
- *Fix:* Make the line "the Peking text is a Chinese embroidery of Japan's wishes" (wording sharpened, clauses added to alarm the powers). This still makes Victoria's "clerical error in the version reaching Tokyo" necessary, and it fits Room 1. In A6: "call the Peking text a Chinese embroidery". In Hist. (L140): "first gave London and Washington a text without Group V and denied or minimized the reports".

**S3. Room 2.7: Saionji is the wrong carrier, and Katō's false belief has no ground.**
- *Where:* Room 2.7 (L133), A3 wound 1 (L151), A6, E (L195).
- *Problem:*
  - From June 1914 the Seiyūkai's proof is Hara Takashi's to use, not Saionji's. Saionji is a genrō who kept clear of party fights, and Room 3 counts him as one of the genrō Victoria relies on.
  - No scene shows how Saionji comes to share the concern (Room 3, L134). His only on-page act is offering a dirty card.
  - Katō "believes to the end of his life" that she put the papers out, but nothing in the draft gives him a reason to.
- *Fix:*
  - The message comes from Hara, carried by a Seiyūkai member or by Hara's man. Saionji stays the one genrō who is told of the offer and approves her refusal, which also gives his alignment its one line.
  - Give Katō a ground: Ōura's own police log the secretary's visit to the Legation, and in July Katō reads the log.
  - Move the `CT-SAIONJI` note in E to fit.

**S4. A6 storyline text: three factual slips and editorial asides.**
- *Where:* A6 (L180).
- *Problem:*
  - "the week Ōkuma's party sweeps the general election": the Dōshikai was Katō's party (he was its president), not Ōkuma's. Ōkuma had his own small Kōenkai (12 seats).
  - "the genrō of her own 1838 generation": among the genrō only Yamagata was born in 1838. Matsukata was born in 1835, Inoue in 1836, Ōyama in 1842 and Saionji in 1849. Ōkuma is not a genrō.
  - "a constitutional commonwealth has just used Japan's unelected elders…" and "What galls most is…" are the narrator's verdicts. AGENTS.md: the storyline "must read as what happens".
  - "containing the army's anger over Manchuria's closed acres" runs ahead of A3 wound 3, where that charge forms only after 1923 and 1929. Until 1922 the anger is over the April 1915 pullback.
- *Fix:*
  - "the week the cabinet's parties sweep the general election".
  - "walks straight past Katō to the genrō, Yamagata among them, born the year she was".
  - Replace the asides with events, for example "Tokyo's papers print the Pacifican signature beside Japan's", and let the reader judge.
  - "containing the army's anger over the April retreat until he is gone".

**S5. A4b contradicts L1599 and A4 on what turns the 1919 minutes into a charge.**
- *Where:* A4b journal bullet (L169) vs A4 item 2 (L160) and the D-5 option (L255).
- *Problem:* L1599 says the 1919 minute adds a count on its own ("They add a count: he traded Siberia's independence for grain contracts"), and the charge "is one chain: the promise of 1918, the trade of 1919, the siding and the lie". A4b says her 1915 note "is what turns the minutes into a charge". That changes canon's chain, and A4 says the point stays in the bible only. Also, the 1919 figures count Siberia's grain (L1556). They say nothing of Manchuria in 1915.
- *Fix:* "…and her own unanswered note about the farm-land clause becomes a second count she keeps to herself." For her to see the 1915 reason, she must also ask for the 1915 instruction's minute and its two figures, which should exist under L1066. Name that minute in A4 item 2.

**S6. "Hawaiʻi before 1874" points at the wrong scar.**
- *Where:* Move 1 item 3 (L83), Room 2 (L128).
- *Problem:* Canon's wound is her own Puʻuloa lease of 1874 and what followed: illegal ordinances, an ignored judgment, and a lease turned into a garrison. L1599: "she let Hawaii's sovereignty be stretched after 1874 and let the 1876 judgment go unenforced". "Before 1874" points at nothing in canon and loses her guilt, which is the stronger motive.
- *Fix:* Have her argue from Puʻuloa: "I signed a lease once." Yamagata hears self-accusation, not a lesson, and that is why he believes her.

**S7. Viewpoint: the narrator says what the draft says is unspoken.**
- *Where:* Room 2.7 (L133), "Her reasons stay her own, and she gives none: [reasons]"; `C` item 3 (L206), "thought he heard"; Room 2.7, "the reader knows it, and nobody ever tells him".
- *Problem:* A4b sets up the journal and the interpreter as the devices that carry the inside story. The narrator then hands out her reasons and Yamagata's thoughts anyway, which spends the reticence the scene depends on.
- *Fix:* In Room 2.7, cut the colon clause. The reasons can appear later, partly, in the 1921 self-justification (A4 item 1). In the audition, end on what Yamagata does (he turns back to the first leaf, or puts the paper face down), not on what he thinks.

**S8. Drafted dialogue: neat epigrams and stock constructions.**
- *Where:* Room 1, Room 2, Room 2.5, Room 2.7, Move 1 item 3, Room 3.
- *Problem:* These lines are stock constructions:
  - Victoria: "Take the trade … Do not put Japanese ploughs on Chinese soil." (balanced antithesis, L83)
  - Victoria: "Trade builds partners; leased soil breeds landlords, and landlords always call in regiments." (chained aphorism, L128)
  - Victoria: "she has come to change a draft, not a government" ("X, not Y", L133)
  - Katō: "foreign policy belongs to the cabinet, not a committee of retired gentlemen" ("X, not Y", L126)
  - Kiyoshi: "I did not give up a throne to command a coast-guard squadron." (punchline, L129)
  - Yamagata: "a great power that leaves its frontier unsettled is called foolish by its grandchildren" (proverb-shaped, L128)
  - Katō's parting line "understands our elder statesmen better than our parliament" (L134) is a quip. The draft itself flags Victoria's reply.
- *Fix:* Give each speaker something concrete and particular instead of the shaped sentence:
  - Katō cites Article 55 of the Constitution or names the cabinet's date of decision.
  - Kiyoshi gives tonnage, for example "Without Martinez oil the western squadron has nine days at sea."
  - Victoria to Saionji's (Hara's) man: "Thank you. Please give him my regards," and nothing else.
  - Yamagata asks a question instead of stating a maxim.
  - The journal's "clerk in a frock coat" line was approved by the author for the journal. Its wording is still epigrammatic; the author may want it rougher.

**S9. Contest, not plan: the opponents never take anything that matters.**
- *Where:* A2c (L138–145), Room 3 (L134), A2b Ōkuma row (L114).
- *Problem:*
  - Each of Katō's four moves fails or costs Victoria only something peripheral: two days, middle-class goodwill, and a slur on Kiyoshi that he absorbs.
  - Yamagata accepts, Satsuma agrees by midnight, and Ōkuma "reads the room in three seconds" and folds "in minutes".
  - The outcome never wavers. The opponent fights, but the result is still the plan.
- *Fix:* Let one counter take something concrete. For example, Ōkuma does not fold. He holds the farm-land article as "under study" (his RI instinct protects the Army's face), and Victoria buys it out with the co-guarantee or signature. Japan never asked for that coin, so R6 stays intact and the favour becomes a price she pays under pressure. Alternatively, Katō's clock half-works: Yuan initials the business-lease article early, and the farm-lease line has to be cut from a text already half-agreed.

**S10. Wound 2: the tariff pledge is a burden on Japan, not a favour to it.**
- *Where:* A3 wound 2 (L152), Room 3 aside (L134).
- *Problem:* The joint 5 per cent undertaking binds Japan to China. It is a price Japan pays, so it cannot be "a gift it did not ask for and cannot return".
- *Fix:* Limit the unasked favour to whatever B1 leaves of the co-guarantee or signature. Treat the tariff undertaking as part of the price.

## Minor / optional

- **M1. Kiyoshi's age** (L86, L113). "aged 55, one year older than Katō" while Katō is also 55. Kiyoshi was born in 1859 from a spring-1858 conception (CT-KIYOSHI), so he is 56 in spring 1915. Fix: "aged 56, a year older than Katō".
- **M2. Dates of Room 3.**
  - A2 Move 3 heading (L95) says "early April"; `C` item 6 (L212) says "mid-April". A1b (L66) says she hears the gramophone "a fortnight before" Room 3, from about 20 March. Room 2.7 is set "first days of April", before Room 3.
  - Fix: pick about 8–10 April throughout and change "a fortnight" to "three weeks".
- **M3. Platform or road.** A1b (L58) and `C` item 1 (L202) put the party behind the station barrier, but they "drive" to Tokyo (L60). Fix: the car is held at the station square while the platform crowd spills out, or the party takes the train after Ōkuma's has gone.
- **M4. When the journal entry is written.** A4b (L169) says "the night after Chinzansō"; `C` item 3 (L208) says "Journal, the same night". Fix: "that night".
- **M5. The 1914 cables.** Sources (L282) say "untranslated English diplomatic cables"; Move 1 (L79) says "translated". The record (Dickinson) supports Katō stopping the forwarding of Foreign Ministry telegrams to the genrō. The language detail is unverified. Fix: "stopped sending the genrō the Foreign Ministry's cables".
- **M6. Room 3's "three quiet sentences"** (L134). Sentence (2) is Kiyoshi's. Fix: "two sentences, and Kiyoshi's one".
- **M7. "Crowned head"** (L130, L141). Victoria laid down both crowns in November 1907, and the registry calls her a "dowager diplomat". Fix: "a woman and a foreign queen-dowager" and "a Pacifican dowager queen".
- **M8. "Meiji octogenarians"** (L50). Yamagata is 76 and Ōkuma 77. Only Matsukata (80) qualifies. Fix: "Meiji elders in their late seventies".
- **M9. The CR-090 citation** (L18, L237, L258). CR-090 D-4 lists Itō, Yamagata, Terauchi, Hara, Tanaka and others. It does not list Ōkuma, Katō, Inoue, Matsukata or Ōyama. Fix: "extending CR-090 D-4's tight-cast rule to …". Add Hara if S3 is adopted, and Hioki and Ōura as unregistered background.
- **M10. Housekeeping.**
  - The blank line at L260 splits the Decisions table, so D-10 to D-17 render without a header.
  - Header L4 says "D-1–D-9 are still open" and L8 says "Next: … then a fresh-context review". Both are stale.
  - In B, the `CT-KURODA-KIYOTSUNA` bullet (L197) is nested under the `historical_background.md` bullet, and two `historical_background.md` bullets (L196, L198) should be merged.
- **M11. Seiyūkai slogan** (L63). "the cabinet is spending the Army's money" is garbled. The Seiyūkai attacked the money spent *on* the Army's two divisions. Fix: "spending the people's money on two divisions".
- **M12. Kiyotsuna's age** (L174, L214). He is historically born 1830 and died March 1917, so he is 84 or 85 in March 1915 depending on his birthday. Verify, or write "past eighty".
- **M13. A5's signal** (L174). "To Tokyo's House of Peers, the quiet call signals…" turns the private call into a political signal, the use the same paragraph rules out. Fix: drop the sentence or make the signal unintended ("Tokyo's peers notice it anyway").
- **M14. "Old Count Kuroda"** (L131) is ambiguous next to Count Kuroda Kiyoshi. Write "Kiyotaka".
- **M15. Court texture (optional).** "Empress Teimei" is a posthumous name (1951); write "the Empress". Court mourning for Empress Dowager Shōken (died April 1914) runs until April 1915 and delayed the enthronement to November, a detail the courtesy audience could use.
- **M16. "Silences it forever"** (L154) is a flourish. "After Kronstadt nobody prints it again" says the same thing plainly.

## Historical checks

| Claim | Verdict | Source |
|---|---|---|
| Demands handed 18 Jan 1915 by Hioki Eki to Yuan; leak in Feb; revised demands 26 Apr; (ultimatum 7 May); treaties 25 May | confirmed | FRUS 1915; standard chronology |
| Hioki Eki Japan's minister in Peking 1914–16 | confirmed | standard reference |
| Japan first gave London/Washington Groups I–IV without Group V, then admitted it as "wishes" (late Feb) | confirmed; "called them an invention" overstated (denial/minimizing) | Nish 1977; Dickinson 1999 |
| Katō kept Group V and the 1914 cables from the genrō | confirmed in substance; "translated/untranslated cables" unverified | Dickinson 1999 |
| Katō born 25 Jan 1860 (55); resigned Aug 1915 (reshuffle of 10 Aug); PM 1924–26 | confirmed | standard reference |
| 25 Mar 1915 election: Dōshikai 153 of 381 (Seiyūkai 108) | confirmed | [1915 Japanese general election (Wikiwand)](https://wikiwand.com/en/articles/1915_Japanese_general_election) |
| Ōkuma's train tour from 16 Mar, five days, Tokyo–Osaka–Kanazawa–Nagoya–Tokyo–Yokohama–Tokyo, two-minute stops, speeches from the window, aged 77 | confirmed | [NDL, Election Campaign Tours](https://www.ndl.go.jp/modern/e/column/08.html) |
| Ōkuma's speech recorded on gramophone for the 1915 election | confirmed; "first time in Japan" unverified (Schmidt 2021 is the right source) | [Edo-Tokyo Museum postcard 94652094](https://museumcollection.tokyo/en/works/6549421) |
| Ōura scandal: funds via Hayashida Kametarō to members over the two-division bill; election interference; charges surface ~May; Ōura resigns 29 Jul 1915 | confirmed | [Ōura scandal (Wikipedia)](https://en.wikipedia.org/wiki/%C5%8Cura_scandal); [NDL portrait](https://ndl.go.jp/portrait/e/datas/450) |
| A Diet sitting in late Mar–Apr 1915 | wrong: dissolved Dec 1914; special session May–June 1915 | standard reference (36th special Diet); not web-verified |
| Yamagata b. 14 Jun 1838 (76); Ōkuma b. 11 Mar 1838 (77); Inoue b. 16 Jan 1836 (79, d. 1 Sep 1915); Matsukata b. 1835 (80); Ōyama b. 1842 (72); Saionji b. 1849 (65) | confirmed | standard reference |
| Ōkuma installed by the genrō in April 1914 | confirmed | standard reference |
| Yamagata's Chinzansō (Mejirodai/Sekiguchi, held until 1918) and Kōkian (Odawara, 1907) | confirmed | standard reference |
| Saionji as the Seiyūkai's channel in 1915 | doubtful: Hara Takashi was its president from June 1914 | standard reference |
| Kiyotsuna aged 85 in March 1915 | unverified (84 or 85) | registry gives only 1830–1917 |

## Literary effect

- **Agency is good where the draft gives it.** Yuan stalls in his own interest, Kiyoshi acts for the fleet he paid for, and Katō's constitutional case is true. The teahouse Victoria cannot enter, Ōyama's unanswerable joke and the quiet return to Honolulu are the strongest material in the CR.
- **The contest still resolves too smoothly (S9).** Every counter-move is absorbed, and the cabinet scene is a ratification rather than a fight.
- **Victoria's one flaw is the slip.** It costs her two days and nothing she wanted. Tying the slip to a real loss would make the flaw count, for example the farm-land article surviving into a half-agreed text.
- **Viewpoint is undisciplined.** The draft sets up the journal and the interpreter as the devices that keep the inside story off the page, then has the narrator explain her reasons, Yamagata's thoughts and the reader's knowledge (S7).
- **The dialogue leans on shaped sentences (S8).** Most memorable lines are antitheses or maxims. The Satsuma dinner shows how well the draft works without them.
- **The Puʻuloa argument (S6) and a chosen, not innocent, blindness (B3) would make Victoria more culpable and more interesting.** That is the direction the CR says it wants.

## Verdict

Not ready to integrate. It is ready after the three blockers: B1 (define the co-guarantee or drop it, with Senate consent and a ledger row if kept), B2 (labels in A6) and B3 (Victoria's knowledge of the tables, or a declared canon tension). S1, S2 and S4 change text that goes into A6, the bible or the historical background, so they should be done in the same pass. The other should-fix items are literary and can follow.
