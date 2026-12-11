# CR-111, revision 5 — fresh-context review

**Access and conduct.** I read `AGENTS.md`, `CR-TEMPLATE.md`, the whole of `CR-111.md` (revision 5), every storyline line it cites and their neighbours in `master_storyline.md` (unchanged since `92b3dbd`), the relevant parts of `canon_facts.toml`, `character_registry.json`, `character_bible.md` and `commitments/data/ledger.toml`, the sibling drafts `CR-108` (revision 16), `CR-109` (revision 7), `CR-112` (revision 3) and the supplied copy of `CR-110` (revision 7), and passages of `CR-072-party.md`, `CR-091.md`, `CR-105.md` and `CR-107.md`. I read no `-review` or `-outline` file and nothing under `outputs/sessions/`. The book scans were read with grep and sed only. I ran `preflight.py --draft` on the candidate (0 errors, 1 expected warning on `CR-110`). I changed, moved and deleted nothing; this file is my only output. This is a fresh-context review, not a self-review.

## 1. Summary

**Verdict: not ready to integrate. Five blockers, all repairable in one revision without reopening an approved decision except B1 and B2, which need the author.**

- The third movement (§A3) is the strong part. It respects `L390`–`L398`, and `T-5` is honestly argued.
- No protected intent is touched. Nothing bears on Noe Ward, Julian, the Hawaiian throne or extermination. "Dictatorship" stays the Committee's word and the author's quoted word; the Chronicler is not made to endorse it. Nobody is named as killing anybody.
- No new named character. Synopsis form is kept; the two sample lines are labelled.
- The weak part is the front half. The ladder for 1844–45 was not updated when `CR-108` moved from revision 10 to 16. Two "rules of telling" contradict APPROVED canon lines the draft never cites. The merge order no longer matches what the text depends on.
- More than half the file is design and rules, not storyline fact. It needs a second integration target (§6, last item).

## 2. Blockers

### B1. "Never forgetting a name is Silas's gift" contradicts APPROVED canon

**Problem.** `CR-111` §A0.3:
> "**His memory is for particulars, not names.** … Never forgetting a name is Silas's gift (`CR-105`) and stays Silas's."

`master_storyline.md` `L921` [APPROVED — CR-105]:
> "He has the gift his father had before power: frightened men stand when he is with them, and he does not forget a name."

Canon gives the gift to Elias "before power". The draft denies it to him at all, cites `CR-105` for the denial, and lists no tension. `CR-109` A2.6 also has him, in January 1850, name "every boat's steersman to the crowd without a paper".

**Proposed fix.** Use canon; it serves the CR better. Until about 1849 he does not forget a name. After the crowd, names go and particulars stay (the roof a man came off, `CR-109` A3.1). That is one more price of the ladder, and `L921`'s "before power" becomes a planted line. Otherwise add `T-6` with both cases for the author.

### B2. The staff's-rule example for 1853 contradicts APPROVED canon on Genth and *On the Public Arts*

**Problem.** `CR-111` §A3.1:
> "In 1853 he prints Genth's report against his own mill (canon, `L364`): the rule that an unwelcome result is published was Genth's condition for coming, and by 1855 it is 'the Assayer's way'."

`L269` (Genth arrives in 1851): "In 1850 the office finds the ten-dollar pieces of the Miners' Bank of San Francisco underweight … and Elias publishes the result over their protests."
`L272` [APPROVED — CR-049], Elias's own memorandum, begun before Genth's contract: "no one may make him give a false account of that work: not a patron, not a minister, not I. … Genth's contract is its first clause put into practice."

In canon the rule of the honest, published account is Elias's own, as lawgiver, and predates Genth. The draft makes it Genth's rule that Elias later appropriates. Neither `L269` nor `L272` is cited or listed as a tension. `D-1` ("Genth, Zeuner and Marcus Vance write them; Elias adopts them once proven") is approved, but this example is the wrong one.

**Proposed fix.** Keep `H-3` for what canon allows: examination, drill, forms, the general staff, the register's procedures. Take publication out of the list. State the division once: the nomos is his (`L272`); the routines that carry it are the staff's. Add `L269` and `L272` to the anchors. If the author wants publication to be Genth's, that is a canon tension against `CR-049` and needs Case A / Case B.

### B3. The ladder for 1844–45 is stale against `CR-108` revisions 11–16 and `CR-112`

**Problem.** The Status and Depends-on lines still cite "`CR-108` revision 10"; `CR-108` is at revision 16. Three rows did not follow.

1. *The solo turn.* `CR-111` R2: "One sentence on land titles, in their camp, at night … the solo turn is `CR-108` A2.2." `CR-108` revision 11 note: "Elias does not turn the riflemen alone." `CR-108` §A2.2: "the verdict is his, the argument is Wilson's and the promise is Pico's." `CR-112` `D-17`: "Elias stands beside McKinley and Wilson at Providencia, not alone."
2. *Caleb.* `CR-111` R2: "**Caleb** gets him past the pickets and for the first time only watches"; §A4: "1845: Caleb opens the door and watches." `CR-108` §A2.2 (revision 15): "Inside the firelight it is Caleb who gets the answer, from a man he walked the trail with … He brings it to Elias."
3. *La Brea is missing.* `CR-108` revision 12: "adds the rung this section lacked (`D-45`): November 1844, the report to Castro at La Brea." The ladder jumps from R1 (1841) to R2 (February 1845). §A1 phase 1 gives November 1844 one line and does not name La Brea or the ford. `CR-112` §A7.1 treats it as the root of Castro's whole arc.
4. *Pico is missing from R2.* `CR-112` §A2: Pico first sees him "on the field at Providencia". R2's givers are "Two companies of riflemen" only; Pico's promise is what moves them.

The body does say Providencia, not Cahuenga; that correction held. The word survives only in the revision-3 note ("`CR-108` revision 11 (Cahuenga; …)").

**Proposed fix.** Insert a rung for La Brea, 22–23 November 1844 (20): Castro gives a hearing and then his trust ("never checks another report"); what Elias does is the count, the road and the ford; friendship: Castro. Rewrite R2: givers are the riflemen and Pico; what he does is the verdict on the eve and fetching the one man who can promise; Caleb gets the answer and then watches. Delete "the solo turn". Update §A4 (Caleb 1845; Castro from La Brea). Cite `CR-108` revision 16.

### B4. The merge order is circular with `CR-112`, and the Status block does not say so

**Problem.** Stated order: `CR-108` → `CR-110` → `CR-109` → `CR-111` → `CR-112`. `CR-111` says: "Rungs R0–R8 cite them section by section; R9–R11 rest on `main`." That is no longer true. R9, §A3.1, §A3.2, §A3.5 and §A4 state as fact what only `CR-112` §A7.2 establishes: "Alvarado, a Councillor since 1852 and godfather by now to half the Republic … resigns his seat and goes to San Pablo." Nothing on `main` or in `CR-108`–`CR-110` gives him a Council seat, the notes or the foreclosure. `CR-112` in turn rests on `CR-111` (`D-23`, Benicia, the warning of 1855).

The Status block is also stale: "**Next:** … a short CR on the four elders after 1856 (proposed number `CR-112` …), which will settle `D-23`". `CR-112` exists at revision 3 and `D-23` is settled. `CR-112` is absent from **Depends on**.

**Proposed fix.** Either integrate `CR-111` and `CR-112` in one pass for §5–§8 of the storyline, or have `CR-112`'s Alvarado sentences for `L280`–`L292` and `L361` go in before `CR-111`'s `L361`/`L390` sentences. Say which in both files. Add `CR-112` revision 3 to **Depends on**; rewrite **Next** and the standalone merge check.

### B5. The registry list names a retired ID

**Problem.** §B and §E list `CT-VICTORIA-KAMAMALU`. In `character_registry.json` that record is "Victoria Kamāmalu (retired duplicate identity)", `retired_alias_of_CT_KAIULANI_under_CR027`; `character_bible.md` L823: "CT-VICTORIA-KAMAMALU redirects to active CT-KAIULANI." Preflight does not catch it.

**Proposed fix.** Replace with `CT-KAIULANI` in both places.

## 3. Substantive

### S1. Who moves the regulars: three passages contradict §A3.3, `D-5` and `T-5`

§A3.3: "Castro's regulars do not move on the First Minister's word. They move when the President … gives the order himself." Against it:
- §A1 phase 8: "when he calls, 'regular forces and loyal citizens' come."
- §A1, Castro: "In June 1856 the regulars who answer Elias's call are Castro's."
- R10: givers are "Castro's regulars and 'loyal citizens'"; "they come when he calls"; "**Castro's** army answers."

*Fix.* R10's givers: the citizens (to him) and Vallejo (the order). Castro's regulars "wait for the President", as §A4 already says. Reword the three passages.

### S2. Five idle weeks: why does Vallejo wait for Elias?

§A3.3: Vallejo "does not hesitate now, and has nothing to act with until the regulars can be brought up from Monterey and Benicia." The Committee rises in mid-May. Benicia is thirty miles from the city. Elias lands "in the third week of June". A President who does not hesitate and commands the army would have acted in May. As written, either Vallejo hesitates again (against the text) or the regulars are being held for Elias (against `D-4`/`D-5`).

*Fix, one of:* (a) Vallejo will not send conscripts of 1855 into a city of six thousand armed men without a civil force beside them, and only Elias can raise one; that makes the gift of R10 necessary and keeps `D-5`. (b) Castro advises against it until the arsenal ground and the river are secured; this would fill the OPEN item on his part. History offers a model for a stalled government: Sherman could get no arms and resigned his militia command.

### S3. Rule 4, "He holds no chair until the Chancellorship", is false as worded

He is Director of Mines (1848), Superintendent with "a seat on the council" (`L282`), and "**First Minister**, head of the Californian Council of State" (`L390`). The rule means the presidency. Say so: "He never holds the presidency; every office he holds before 1856 is appointed, not won."

### S4. §A0.6, "he makes no new friend among Californians", contradicts `CR-109`

`CR-111` §A0.6: "After the crowd knows his name he makes no new friend among Californians … At home he gains followers, colleagues and debtors."
`CR-109` A3.2: "David Broderick … has his company's engine paid for, and the Republic gets its first friend among the newcomers' leaders."
Canon also puts Hikozō "in Elias's household" (`L328`), and makes Sherman's tie "professional respect" (`L392`).

*Fix.* Change `CR-109`'s word to "ally" or "debtor" (it fits R10), and soften §A0.6 to "no friend who is not also something else to him". Note the fix under Impact notes for `CR-109`.

### S5. The end of alignment is dated October 1847; `CR-108`'s scene cannot happen then

§A1 phase 6: "**The end of alignment** | October 1847 | … Castro asks for a share and is refused." R6 files it under 1846–47. `CR-108` §A5.6 has Elias answer: "mine were registered as a private surveyor before I held the Mines office", and Castro "throws back the envoy's commission at Querétaro and the sealed registry itself." The commission is December 1847, the registry spring 1848, the Mines office late 1848. `CR-109` A1.6 says "In 1847 Castro asked". The three drafts need one date. Spring 1848 (the sealed registration) fits all the words if "before I held the Mines office" is cut from `CR-108`. Then phase 6 reads "October 1847 – spring 1848" and phase 7 still begins in October 1848.

### S6. "One short essay" ignores the Chronicler matter `CR-110` already puts in 1855–56

Rule 10: "One short essay, at the end, declines to choose among the accounts." §A3.6: "it compares him with no one."
`CR-110` `D-24` (APPROVED): "The Solon–Poplicola essay sits in the chapter of 1855–56, when Vallejo names Elias First Minister." `CR-110` also places "the hall of 1856, a short forensic bridge", and `CR-107` keeps Peirce's 1856 interchapter. So the same stretch carries two essays, a bridge and an interchapter.

It also bites on content. The Solon essay praises Alvarado the lawgiver in the chapter where `CR-112` ruins him. That can be a strength, but no draft says it is intended.

*Fix.* §A3 should place all four pieces in order and say what each may not repeat. Reword rule 10: one essay *about why he was followed*.

### S7. The courtship and Hawaii's reasons are missing from the third movement

`L390`: "The controversy surrounding their increasingly public courtship makes every concession a question of both sovereignty and family." `L315`: the negotiations "will eventually produce a confederation that precedes their marriage." §A3 never mentions the courtship. Yet the Committee's charge is "a *combined personal* dictatorship" (`L392`), and the courtship is its obvious evidence. §A4 gives Victoria one line.

R11 lists "Two governments … Hawaii's legislature" as givers. The CR's question is "why so many people wanted him to have" each gift. For Hawaii it gives no answer: nothing on Alexander's reason (`L296`, `L315`), Victoria's, or the legislature's price (`L398`–`L402`, the penal contracts).

*Fix.* One bullet in §A3.3 (the handbills use the courtship); one in §A3.4 on what Hawaii gives and why, from canon only.

### S8. R5 carries an unapproved proposal and sits oddly with §A0.1

R5: "*This outline proposes* that the survivors are the first men who are his and not Caleb's." The wording is left over from another document, the claim is in no row of `## Decisions`, and `CR-108` §A4.1 does not say it. Mark it PROPOSED in the table or cut it.

§A0.1 calls the knoll one of two things he *takes*. R5 lists it as a rung with givers ("A commission as Castro's aide and the flank"). Both can hold, but say it: the commission and the flank are given; overruling the older men is taken.

### S9. Alvarado: what revision 5 missed

The four passages are in line with `CR-112` §A7.2. Left over:
- Revision-3 note: "Alvarado is last seen in public at Monterey in late 1856". `CR-112` `B2`/`T-4`: "his last before 1861". `CR-112` §B says the status line was to change. Revision 2's "(where Alvarado is last seen)" has the same fault.
- §A3.5: "A year ago he sat on California's Council". He resigned after February 1855; the Council sits in late 1856, after Hawaii's November vote. That is about twenty-one months. Write "Two winters ago".
- §B lists `CT-ALVARADO (1856)` only, and omits `L361`, where the new cost of §A3.1 must land (and where `CR-112` §B adds "One sentence").
- §A3.2: Alvarado learns "from the gazette". `CR-109`'s gazette is the quarterly Mines gazette. Say which paper.
- §A4 Vallejo starts at the release of 1846. `CR-112` §A5 (`D-22`, `D-40`) starts him at Sonoma in November 1845, "the one who argues". Add it. §A4 Castro should start at La Brea and end with February 1860 (`CR-112` `D-3`).

Checked and consistent: Castro and Vallejo at Benicia (`CR-112` §A7.1 "his regulars wait for the President"; §A7.3 "gives the order at Benicia (1856)"). Vallejo's warning (`CR-111`: "Elias agrees with every word and changes nothing") against Sonoma, June 1886 (`CR-112`: "I told you in 'fifty-five. You agreed with every word." — "I still do."). Frémont and Carson against `CR-110` (F1, F2, K6; "the only one who knew the founder as a boy").

### S10. "Book I" and "movement" collide with `CR-107`

`CR-107`: "Book I — The Founding | 1824–1887", inside "9 Fixed Movements". `CR-111` uses "Book I" for 1840–56 and "third movement" for 1853–56. Hence a plain error in §A5: "In Book I she appears four times." Abigail also appears in 1863 (`L2091`: Caleb "brings Elias to her door in 1863") and at Donner in 1887 (`L1011`). Rule 9 ("Each movement has a scene in which he is liked") cannot be applied to `CR-107`'s grid as written.

*Fix.* Say "before 1857" and "the years 1853–56", or map the three stretches to `CR-107`'s chapter numbers.

### S11. The H- and Q-numbers have no key, and siblings cite sections this file does not have

Twenty-two of `H-1`–`H-33` and eleven of `Q-1`–`Q-13` are used; none is defined here. The key is in a file a reviewer may not read and integration will not carry. Siblings cite "`CR-111` §H", "`CR-111` C0", "`CR-111` `C2`" and "`CR-111` A7"; none exists in this file (the name is §A6, Abigail §A5). Some numbers differ in meaning across drafts: `H-28` is the narrow vote here and "A neighbour's coin" in `CR-109` A1.4; `H-12` is "no troops of his own" here and "Pico's answer" in `CR-109` `D-26`.

*Fix.* Add an appendix: one line per H and Q (source passage, what is borrowed, where used). Correct the section references in the siblings when they are next revised.

### S12. "Nothing is open" overstates it

- §A3 rests on `CR-109` decisions that are still PROPOSED there: `D-13` (the police board as "the seed of 1856", Broderick won), `D-15` (Castro's testimony), `D-21` (the arrears). `CR-109`: "**PROPOSED by the drafter:** `D-1`, `D-3`–`D-6`, `D-8`–`D-15`, `D-16` … and `D-21`."
- `CR-109` OPEN: "Vallejo's term and re-election before 1855." `CR-111` and `CR-112` assume a continuous presidency from 1850 ("President for seventeen years").
- §A3.3 "The First Minister can pay it" assumes he keeps the Superintendency as First Minister. The ledger (`C-1852-SUPERINTENDENT`) leaves that open. Add it beside the First Ministry question.
- `## Decisions` has no "**PROPOSED by the drafter:**" line, though the toast's wording (`D-9`), the R5 sentence (S8) and the calendar's dates are the drafter's.

### S13. `## E` and `## Fact changes` are thin

- **Amended commitments: none** is wrong. `C-1855-FIRST-MINISTER` gains conditions (`D-3`: decides between sittings; `D-15`: dismissible by the President) and its `quote` is the first sentence of `L390`, which must survive verbatim. `C-1856-CHANCELLOR` quotes `L398` and gains the election at Monterey in late 1856.
- `D-18` creates a statute (an act of oblivion; a bar from office "for a term of years"). Not ledger material by `AGENTS.md`'s list, but it needs a home and a term.
- **Fact changes: none** is formally right. Consider `add` entries so later prose cannot undo approved points: nobody hangs in June 1856; the Chancellor is elected at Monterey in late 1856.
- Registry notes also due for `CT-FREDERICK-GENTH`, `CT-GUSTAV-ZEUNER` (`D-1`), `CT-PIO-PICO` (phase 3), `CT-KIT-CARSON`, `CT-HECO`, `CT-MANJIRO` (§A0.6) and Abigail (§A5; I found no registry ID containing ABIG or MERRITT, so look it up).
- §B omits `historical_background.md`, where `AGENTS.md` wants "historical research, bibliographies and reasons for proposed divergences", and `change_requests.json`.

### S14. The calendar leaves the country without a government

`D-20`: rolls handed in "before the month ends"; "he and Vallejo sail in the first days of July". Within days of an insurrection, with jury trials pending (`D-18`), the President and the First Minister both leave for five to six weeks. Say who governs (a Council member; Castro commands) and when the trials sit, relative to the September vote that "San Francisco's members vote against".

Also: "His answer to Elias's account reaches Sacramento in July." Elias is at sea or at Honolulu all July. He reads it in late August. Set piece 6 should say so; it is a better scene.

## 4. Minor

- **M1.** §A1's opening paragraph is printed twice. "The end" is printed twice (after the ladder and as §A3.7).
- **M2.** Revision-3 note still says "Cahuenga" for February 1845.
- **M3.** R6 "**Caleb** asks for parity and gets it." `CR-108`: Elias "offers him a third. Caleb asks to stand level with" Quiroz, at a quarter. He asks for less. Write "parity with Quiroz".
- **M4.** §A0.4 quotes `L247` as Elias's method. In canon the phrase is Mexico's need ("Peña y Peña's government needs money and a way to call the peace something other than surrender"). Paraphrase; do not quote.
- **M5.** Three anchors start mid-word: `L220 ("o Pico governs…")`, `L228 ("mont fortifies…")`, `L247 ("…Vallejo, Fr")`. They pass preflight; they read badly.
- **M6.** `D-3` says "able to decide without its assent"; the text says "can settle between sittings what the Council used to vote on". Use one. `D-17` is APPROVED for "no shot"; the text tags it `MODEL; VERIFY`. I checked: nothing later in canon speaks of shots in 1856 (`L880` only "the bankers' and vigilantes' power"; `L662` only that Elias "broke the committee"). Close the `VERIFY`.
- **M7.** "The regulars take the arsenal" in San Francisco. Canon's arsenal is at Benicia (`L353`). Write "the militia armouries".
- **M8.** "the counties that ratified in 1852": the roll voted, not counties. "The counties that carried it by most" (`CR-109` A4.4).
- **M9.** "the Californio militia of the Contra Costa" comes when "Nobody summoned them by law". A militia that musters unsummoned is Sherman's objection in person. Either use that or call them rancheros.
- **M10.** Three people are each the only one who wants nothing: Carson ("the only one who asks nothing"), Lot ("the first friend who needs nothing", "the one person who … wants nothing"), Alvarado ("never asks"). In `CR-110` F2 Carson does ask one thing, to be read to. Keep the device for Lot.
- **M11.** "She is the first person since Santa Barbara to tell him no across a table and keep it." The chief assayer of 1849 "will not countersign" (`CR-109` A1.8), and keeps it.
- **M12.** Set piece 3 offers "a miner's or Sherman's view". Neither is a Core POV in `CR-107`; it would be an interchapter (cap ≤ 3) or Sherman's letters (Layer 3). Set pieces 4 and 8 name no viewpoint.
- **M13.** §A5: "She kept house for the boy at thirteen" reads as her age. She is fifteen in 1837 (`L195`, `L298`).
- **M14.** Ages in the ladder are all exact only if he was born between about 21 February and 19 March 1824 (20 on 20 February 1845; 16 on 19 March 1840; 27 on 31 May 1851). Canon says "about 1824". Mark the ages "about" or fix a birthday.
- **M15.** §A0.5 lists Lot among those the magnetism "does not carry"; §A0.6 and §A4 make him the friend. Canon's "occasionally his most uncomfortable mirror" supports the second.
- **M16.** "a Californian councillor" (§A3.5) and "a Councillor" (Alvarado) are members of two different councils. Write "a Californian delegate to the Confederal Council".
- **M17.** *Hist.*: the Committee's "companies were raised to hang ballot-stuffers". It hanged killers and deported the ballot-stuffers.
- **M18.** §A1 phase 8, "Broderick builds one only in 1866": `L662` gives him "San Francisco's Democratic machine" already. Write "builds Elias a party only in 1866".
- **M19.** `## Sources`: the 1856 entry says "**Not verified in this pass**". It is verified below; replace the note.

## 5. Historical spot-checks

| # | Claim (where) | Result | Source checked |
|---|---|---|---|
| 1 | The Committee of 1856 hanged four men (§A3.3, Sources) | Confirmed. Only two of the four (Casey, Cora) fall before late June by my recollection of the dates; bears on the OPEN item | [Wikipedia, San Francisco Committee of Vigilance](https://en.wikipedia.org/wiki/San_Francisco_Committee_of_Vigilance); dates of the later two not re-verified |
| 2 | The second Committee was far larger than the first (`L392`, §A3.3) | Confirmed: it claimed 6,000 | same |
| 3 | Its core was the men of 1851 (§A3.3) | Confirmed: reorganised 14 May 1856 largely by the 1851 leaders | same |
| 4 | Sherman "in banking and the militia" on the government's side (§A3.3) | Confirmed: a banker, major-general of the militia's second division; he resigned | same |
| 5 | The Committee aimed at Broderick's machine (§A3.3) | Confirmed in substance: the page says a Democratic machine dominating the city, without naming him; `CR-072`'s sources name him | same; `CR-072-party.md` |
| 6 | The first Committee hanged men ("as the Committee hanged others") | Confirmed: four, June–August 1851 | same |
| 7 | The panic of February 1855 (R9, §A3.1; `L361`) | Confirmed for San Francisco (closed 22 February; about 200 firms). The St. Louis parent suspended on 14 January, so canon's "In February 1855 the failure of … parent house" is a month loose | [Wikipedia, Page, Bacon & Co.](https://en.wikipedia.org/wiki/Page,_Bacon_%26_Co.) |
| 8 | Houston refused the demand to execute Santa Anna (model for `D-6`) | Confirmed: "many in the army and government were loud in their insistence that he be shot, or hanged" | Haley scan, about line 16050 |
| 9 | Houston "later wrote that preserving that life was the offence charged against him" | Not found in Haley; the cited *Writings*, vol. VI, not checked | — |
| 10 | Houston resigned a governorship in 1829 and went to the Cherokees (§A5) | Confirmed (16 April 1829) | Haley scan, lines 5871, 32763 |
| 11 | Weber: authority lasts only while the proof keeps coming (rule 3) | Confirmed: "If proof fails to materialise … there was a chance that his charismatic authority would vanish" | Weber scan, lines 16319–16323 |
| 12 | Weber, ch. 3, §12a exists and treats routinisation (Sources) | Confirmed | Weber scan, line 16752 |
| 13 | "Privately it is his Lodi" (R2): the night Bonaparte first thought himself superior | Confirmed. Dwyer adds that the real turn came days later at Pizzighettone | Dwyer scan, lines 703–704 |
| 14 | Bonaparte did not carry assemblies by speaking (model for rule 5) | Confirmed: the Elders "a fiasco", the Five Hundred "a disaster" | Dwyer scan, line 1454 |
| 15 | The dissenter nominates; "the man the country already knows" (§A3.5, `H-22`) | Confirmed as model: December 1847, "they all know the man" | Turner scan, lines 6400–6412 |
| 16 | Where a following is commanded the vote is unanimous (§A3.5, `H-28`) | Confirmed as pattern: repeated unanimous affirmations | Turner scan, lines 2608, 6412, 7257, 7453 |
| 17 | Alvarado "took the presidio in 1836" at Monterey (§A3.5) | Confirmed (night of 3 November 1836) | Miller scan, line 1974 |
| 18 | Alvarado at San Pablo from 1848 (revision-4 note) | Confirmed: "Ranchero at Rancho San Pablo, 1848–1882" | Miller scan, contents |
| 19 | The Monterey house sold in 1855 (§A3.1) | Confirmed: mortgaged to McKinley, foreclosed 1855 | Miller scan, lines 5206–5209 |
| 20 | Houston risked his own credit (model behind `CR-109` `D-36`, cited from here as `H-20`) | Confirmed: "hazarding even his personal credit" | Haley scan, line 1136 |
| 21 | Any claim attributed to Lynch | Not testable. The candidate names Lynch only in `## Sources`; no sentence carries a Lynch claim, and the scan is a Spanish translation | — |

Eighteen confirmed, one loose in canon (7), one not found (9), one untestable (21).

## 6. Integration readiness

**(a) Storyline passages to rewrite or extend.**

| Line | What `CR-111` adds | In its Impact notes? |
|---|---|---|
| `L361` | The cost of the proof of 1855 (§A3.1) | **No.** Shared with `CR-112` |
| `L364` | Genth's report as staff's rule, once B2 is settled | **No** |
| `L313` | The ride with Lot on Oʻahu in 1855 (`D-16`); "the first no he keeps" | **No** (only under `CT-…` notes) |
| `L371` | Vallejo as the one who warns | Yes |
| `L390` | The step; Vallejo's reason and warning; Caleb and Alvarado learn of it | Yes, except the last |
| `L392` | The citizens; the President's order; no storming; the Plaza; trials and sentences; Caleb's letter; Sherman | Yes; the calendar (`D-20`), the handbills and the name (§A6) are not mentioned |
| `L394`–`L396` | The toast; the canoe (`D-21`) | Toast yes; canoe **no** |
| `L398` | Broderick's members and San Francisco's no (`D-22`); the nomination; Alvarado as guest (`D-23`) | Nomination and one clause yes; `D-22` and `D-23` **no** |
| `L2091` | Caleb's trajectory entry: the letter of 1856 | **No** |
| Unresolved list (near `L2161`) | The two new OPEN items | **No** |

Not covered at all: the hidden coverage comment, `change_requests.json`, `historical_background.md`, the two planning companions. §A0–§A2 and §A4–§A6 change no storyline line; see the last item.

**(b) Lines two drafts would both rewrite, and which goes first.**
- `L361`: `CR-111` §A3.1 and `CR-112` §B. One sentence, written once. `CR-112` owns the fact; see B4.
- `L390`: `CR-111` (text) and `CR-110` `D-24` (essay placement, no fact). `CR-110` first. `CR-112` says "Nothing changes" there, yet `CR-111` adds Alvarado's reaction; correct `CR-112` §B.
- `L392`: `CR-109` A3.2 and A4.6 cite it for the Committee's core and its phrase; `CR-111` rewrites it. `CR-109` first.
- `L398`: `CR-111` only, with `CR-112`'s Alvarado clause. `CR-111` writes it.
- `L282`, `L353`, `L385`: `CR-109` (ratification, Castro's generalship, Marcus) and `CR-112` (the Council seat). `CR-111` writes nothing there but depends on all three.
- `L218`–`L264`: `CR-108`, `CR-110`, `CR-112`. `CR-111` adds no text; its rules bind theirs.
- `character_bible.md`: `CT-ALVARADO`, `CT-CASTRO`, `CT-VALLEJO` and `CT-CALEB` are touched by all five drafts. Write each entry once, after the last.

**(c) What cannot be integrated until a sibling is.**
- Everything citing R0–R8: `CR-108` and `CR-109`.
- §A3.3's core of the Committee, Broderick as debtor, and Castro's army: `CR-109` (`D-13` PROPOSED, `D-7`).
- Every Alvarado sentence of 1855–56: `CR-112` (B4).
- The placing of the essay: `CR-110` `D-24` (S6).

**(d) What still needs the author.**
1. B1: Elias's memory for names (`L921`).
2. B2: whose rule publication is (`L269`, `L272`).
3. B4: the merge order of `CR-111` and `CR-112`.
4. S2: why the regulars wait for Elias.
5. S5: the date Castro is refused.
6. S6: how many Chronicler pieces sit in 1855–56.
7. S7: whether the courtship enters the Committee's case.
8. S8: R5's proposal about the men of Olompali.
9. The draft's own OPEN items: who, if anyone, the second Committee hangs before he lands (history offers two in May); whether he keeps the First Ministry as Chancellor; Castro's and Marcus Vance's parts at Benicia.
10. New: whether he keeps the Superintendency as First Minister; who governs in July 1856; Vallejo's re-election before 1855 (`CR-109`'s OPEN).
11. `CR-109`'s PROPOSED decisions that §A3 stands on.

**(e) Ledger, registry and facts the draft does not list.**
- Ledger: amend `C-1855-FIRST-MINISTER` (conditions; keep the `L390` quote intact; extend `open`); amend `C-1856-CHANCELLOR` (keep the `L398` quote); extend `C-1852-SUPERINTENDENT`'s `open`. Run `ledger.py check` after `L390` and `L398` are edited.
- Registry: `CT-KAIULANI` in place of the retired ID (B5); notes for `CT-FREDERICK-GENTH`, `CT-GUSTAV-ZEUNER`, `CT-PIO-PICO`, `CT-KIT-CARSON`, `CT-HECO`, `CT-MANJIRO`, Abigail.
- `canon_facts.toml`: nothing required. Optional protective entries (S13).
- `change_requests.json`: an entry with `"facts": []` and the decisions.

**(f) Size.** Small in the storyline, larger around it. About nine passages in §7–§8, perhaps 600–900 words of new synopsis, all sentences gained and none rewritten against. Ten to fifteen character-bible notes. Two or three ledger amendments. No workbook, no population model. A careful half-day if done in one pass with `CR-112` for 1852–56; it cannot start until `CR-108`, `CR-110` and `CR-109` are in.

**A different kind of integration.** Yes. By my count §A3 (about 50 lines) is storyline fact. §A0 (premise and eleven rules), §A1 (the factional arc), §A2 (the ladder), §A4 (the arcs), §A5 and §A6 (about 80 lines) are how to tell facts that other CRs own. `AGENTS.md` says the storyline "must read as what happens, not as an edit memo". None of this may go there. Homes in the repository:
- `book-agent/revision/character_bible.md`, "authoritative character arcs and differentiated voice guidance": §A0.3–§A0.7 under `CT-ELIAS` (its Voice line already says "His memory produces specificity, not clairvoyance"); §A4 split among the named characters; §A5 under Abigail; §A6 under `CT-ELIAS`.
- `book-agent/revision/planning/elias_rise_to_power_1844_1861.md` ("Current planning companion", dated 18 October 2026, a year-by-office table): the natural home for the ladder and the factional arc. It is stale and would be rebuilt from §A1–§A2. `planning/part_i_plan.md` needs the same refresh.
- `book-agent/skills/sierpinski_structure.md`, section "CANONICAL NARRATIVE POV & SPIRALING ARCHITECTURE (`CR-107` Rev. 5, APPROVED)", and the `CR-107` grid from which `beats.json` is regenerated: the eleven rules of telling, once S10's vocabulary is mapped. Rules 7 and 10 (what the Chronicler and the offices may not say) belong with the Chronicler's layer there.
- `historical_background.md`: the models and the H-table (S11).

The CR should say this in `## B`, rule by rule. As drafted, "integrated" would be claimed after five storyline edits while the rules that "bind the scenes of `CR-108` and `CR-109`" lived only in a CR file.

## 7. What works

- **The ladder's idea.** Who gives, what, why, and which friendship pays. It turns a list of offices into a moral account, and the two exceptions (the knoll, the claims) are the right two. With La Brea added it will read as earned from the first rung.
- **Vallejo.** "The man who was never won gives the act its law." The private warning of 1855 repeated in public on the wharf is the best invention in the file, and it pays off in `CR-112`'s exchange of 1886.
- **The refusal on the Plaza** and Caleb's sentence "turned round". Elias spends standing against his own followers for the first time, and it costs him.
- **Sherman's objection** is aimed at the call for citizens, not at the result. It fits canon's "professional respect and disagreement" and his later service under Vallejo.
- **The narrow vote** read as evidence that the following is given. One line, and it is enough.
- **The cost of 1855** (revision 5). The proof that makes him First Minister ruins his godfather, and the choice lay in three years of silence. It joins `CR-112` cleanly.
- **Restraint.** Models off the page; no office tells the tall tale; the essay declines to choose.

**On the three literary questions.** Rungs R3–R8 read as earned, because each has a proof and a loser. R0–R2 and R9 read as a list until B3 is fixed and S2 is answered. The third movement is clear from the landing to the Plaza and blurred before it (S2) and after it (S14). Over-explained: phase 8 of §A1 repeats §A3; "The end" is said twice; §A0.6 states as a law what §A4 then shows; and the "wants nothing" device is used three times (M10).
