# CR-093 outline, Revision 14 — fresh-context review

**Run:** 30 November 2026, late evening, at the author's request, by a separate reviewer given only the outline (commit `8596a21`), `AGENTS.md`, `master_storyline.md`, `ledger.toml`, the character registry and bible, `canon_facts.toml`, and CR-074, CR-081 (outline), CR-083, CR-085, CR-086, CR-088, CR-090, CR-091, CR-092 and the CR-080 outline. The reviewer did not see `CR-093-outline-review.md`, the Rev 13 canon check or the session notes. Spot-checked afterwards and confirmed: L1941's signatory list, the `by = "PAC"` pledge rows of `C-1932-ARTICLE-I`, `C-1932-THALASSIA`'s parties, and CR-074 F4 at line 181.

**Author disposition (30 November 2026, 21:37):** Must fix 1: no autopsy and no rumour on the page. Must fix 2: no initials, and Yi Kang never learns of Unsan, since he would not act on it. Must fix 3 and 4 approved as suggested; Must fix 5 and every Should fix and literary note approved. The provisioners' case against scheduling Japan's Korean contracts is to be stated, with Julian's reasons for keeping them, sound and drawn from his worldview. All applied in Revision 15.

## Verdict

The outline is in good shape and Rev 14's main corrections hold: Article II is read as binding only the Concord, the 1918–21 transit route, Min Yeong-hwan's dates and the rice baseline now agree across all four parts, and all 46 storyline anchors check out. Four problems block approval and a fifth needs one sentence: (1) the Korean strand still echoes Noe Ward's 1888 death through the 1919 autopsy and the "two princes" pairing; (2) Yi Kang's route to "D. K." makes Kahale's identity more public than L1265 and L1555 allow; (3) Case B misses two storyline lines, the conference's ledger entry and the AGENTS.md summary, and gives Korea's pledge row the wrong party; (4) the 0.55 rice line contradicts its own trigger; (5) Korea signing Article I must pass through the Treaty of Seoul's prior consultation with Tokyo. The 1932 payoff is well built, but Julian's acceptance currently costs him nothing.

## Must fix

1. **Protected intent: the Korean strand still echoes 1888** (outline lines 348, 452, 497, 499, 573, 635, 722, 763).
   - **Canon:** L969: Noe dies of typhoid, "certified by Victoria's physician. Her servants swear she was poisoned." L663–665: physicians of the Methodists' medical college at San Francisco save Victoria in 1866, and she copies its case tables.
   - **Wrong:** line 348 makes Seo a graduate of Cooper Medical College, "the same hospital-college whose statistical case-tables taught Victoria to count the sick and dead"; line 497 then gives him a royal death, a poison rumour and a physician's certificate of natural death. Rev 14's transparency sharpens the contrast: a clean Korean certificate beside the opaque 1888 one invites the reader to judge Victoria's. Line 499 adds a mirror: "the son of a concubine the Queen expelled, and Noe Ward's son, Victoria's hānai" casts Victoria as a queen who removed a rival mother. The audit at line 763 ("nothing in CR-093 touches 1888") does not hold.
   - **Fix:** cut the poison rumour and the autopsy (without a colony the rumour has no soil, and Gojong's funeral passes quietly for that structural reason). If the autopsy stays, at least move Seo's degree off the Methodists' college (e.g. Ralston College) and delete the "same hospital-college" clause. Reword line 499 so it does not pair Victoria with Queen Min's expulsion of a rival; "outside the legitimate line" also misstates Julian, the lawful heir by adoption (`AGENTS.md`).

2. **Knowledge: the Kahale cover and Yi Kang** (lines 499, 552, 560, 633, 719).
   - **Canon:** L1265 (APPROVED, CR-092): "Japan's army never learns of David Kahale." L1555: "The crowd hears an old man's mistake"; only "Tate's men and the veterans who know" understand. L1236: after 1907 Kahale is an open secret "among the companies".
   - **Wrong:** line 499 says the 1922 reading "makes 'Private David Kahale, Unsan, 1904' public". It does not. Julian then initials an April 1926 letter to a foreign court "D. K." in the year Tokyo begins to suspect his hand in Seoul (line 522): a written record across a court Japanese eyes watch. Line 499 also has the official account put Julian "under Soberanes"; L1236 has the court gazette announce "a quiet year of engineering and constitutional reading in Monterey and the Sierra".
   - **Fix:** drop the initials. Yi Kang infers it from the 1904 timing and Julian's stated wish and keeps it to himself, or Julian tells him in person with nothing written. Replace "public" with L1555's reading, and correct the Soberanes clause.

3. **Case B is incomplete** (lines 540, 683–685, 725, 783, 790).
   - **Canon:** L1941 (PROPOSED): "China, Caledonia, Mexico, the Gulf Republic and the Confederacy have no programme; they sign both articles and receive the pledge." L1953: the schedule list, which omits Japan's contracts for Korea's crop although L1849 says Japan brings them. Ledger `C-1932-THALASSIA`: `parties = [... "JP", "CN"]`. The `C-1932-ARTICLE-I` pledge rows run `by = "PAC"`.
   - **Wrong:** Case B amends only L1959 and L1895. The `C-1932-ARTICLE-II` and `C-1932-ARTICLE-I` entries quote L1953 and L1941 in `more_quotes`, so changing those lines without the ledger fails CI. Line 684 writes the pledge row `by = "CROWN"`, unlike every existing pledge row.
   - **Fix:** add Korea to L1941; add Japan's Korean (and Formosan) buffer contracts to L1953 and to the `C-1932-ARTICLE-II` quote; add `KR` to `C-1932-THALASSIA`; use `{ by = "PAC", to = "KR", … }`; add Korea to `AGENTS.md`'s CR-086 paragraph ("China, Caledonia, Mexico, the Gulf Republic and the Confederacy as signatories of both articles"). List all of these in D4's §37 entry and the Case B text.

4. **The 1932 rice line contradicts itself** (lines 536–538, 600).
   - **Wrong:** line 537 says the law triggers when the figure "falls below a line", then calls 0.55 "the level of 1931 and just below a normal year, so it can trigger". A repeat of 1931 (0.55) does not fall below 0.55, and 0.55 is 0.07–0.12 *koku* under a normal year (0.62–0.67), not "just below". "Tokyo's negotiators notice how tight 0.55 is" then has no basis as written. Timing is also muddled: a cold-summer call can only be made against the 1930 glut or the 1931 harvest, and a 2 million *koku* buffer alone gives about 0.58, not 0.55, on line 79's figures.
   - **Fix:** make the trigger "at or below" the line, or say plainly that 0.55 caps Japan's call at the 1931 level (that cap is what is tight for a buffer contract). Drop "just below a normal year". Date the call to autumn 1931 to spring 1932 on a short 1931 Korean crop, which also explains the barley hump before the law of early 1932.

5. **Authority: Korea signs a security treaty** (lines 470 and 540).
   - **Canon:** L1241 "coordinated foreign policy"; ledger `C-1905-KR-JP-RIGHTS` "coordinated foreign policy"; the outline's own Treaty of Seoul art. 1: "prior consultation with Tokyo on security treaties".
   - **Wrong:** Korea signs Article I, a weapons renunciation, and P-16 never mentions consultation.
   - **Fix:** one sentence. Seoul consults Tokyo as the treaty requires; Japan, already inside the atomic order, has no ground to object, and the Saitō cabinet says so. It strengthens "in its own name".

## Should fix

1. **"The Crown ratifies"** (lines 8, 541, 600, 683): in canon and the ledger, "the Crown"/`CROWN` is Pacifica's. Write "Korea's Emperor ratifies".
2. **Missionary clause** (lines 425, 585, 673): "no missionary article (as in the Treaty of Edo)" reads as the opposite of CR-088 A1.2, whose Edo treaty *has* a no-missionaries article (the Republic renounces any state-backed or treaty-protected mission). Write "a no-missionaries article". At line 339, say the Saints' mission is private and not treaty-protected.
3. **Stale endorsement** (line 215): the A-12 row still "endorses `CR-080` X-4", against lines 190, 227 and 716 (L1757 stands).
4. **Julian's concealments** (line 497 against 466, 554): line 497 says they "stay canon's own", but P-8 adds one (he never corrects the record about Cho's figures). Name it there.
5. **"Debt … paid"** (lines 466, 562): "paid in 1932 without a word" is the verdict that CR-086's rule (the cost "shown and never named", no sentence calling it settled) forbids in prose. Keep the outline's word out of the storyline.
6. **Silk villages' region** (line 536): CR-090-R1 places them in Nagano, Gunma and Yamanashi, not "Japan's north".
7. **Fact JSON** (lines 739, 748, 756): Min Yeong-hwan's "c. 1924" and Itō's "c. 1916" are entered as exact; mark approximation the way `canon_facts.toml` can. The pattern "Crown Prince Yi Un" will hit the *Hist.* note at line 481 once markup is stripped; phrase the note differently. The alias "Dosan" may collide.
8. **CR-074 F4 citation** (lines 62, 83): F4 is at line 181 of `CR-074.md`; line 268 is J3 item 5 (Logan's firms). Cite both correctly.
9. **Fourth-crown arithmetic** (line 527): Ka Lōkahi votes one per crown, so Korea's 20 million do not make the arithmetic "worse still"; L1871's objection was to a fourth *settler* voice. Reword.
10. **Guard end year** (line 675): ledger plan "ended = 1906" against CR-074 F2's 1888–1905. Amend F2 or use 1905.
11. **Which bargain** (line 465): "Victoria's lifelong question whether her own bargain was worth it" can be read as the 1886 hānai bargain. Write "the Puʻuloa lease".
12. **Queen vs. Empress:** "Queen Min" after October 1897 should be the Empress, at least once with the change noted.
13. **Tokyo's legal objection** (line 538): an export trigger in Japan's contracts touches the 1894 commercial rights and Treaty of Seoul art. 5. Give Tokyo that objection and Seoul's answer; it adds real conflict.
14. **Ledger details:** `C-1918-KR-RAILWAY-BONDS` lists `JP` (the state) where the issuers are Tokyo banks. The Hansung Electric franchise and its 1925–27 buyback bonds are a franchise and a loan with no entry; add one or say why not.
15. **1927** (line 528): "Seoul sounds out", then "Yi Kang declines himself". Say the ministers sound it out and the Emperor overrules them.

## Citation spot-check

| Outline line | Citation | Verdict | Note |
|---|---|---|---|
| 58, 403 | L770 "first Western treaty with Pacifica" | OK | 1878–80; Gapsin stand-aside |
| 59, 428 | L810 "guarantee of Korean territory" | OK | canon says "proposed"; P-2 resolves it |
| 60, 405 | L1011 "first partner to sign a treaty of service" | OK | |
| 61, 406 | L1090 "Korea independent and neutral" | OK | Queen Min survives; "no Governor-Generalship" |
| 440 | L1092 "the guard at Seoul keeps to the palace" | OK | |
| 63, 408 | L1098 "Japan names its new province Enkaishū" | OK | |
| 62 | L1168 "Unsan concession granted by Korea in 1897" | OK | |
| 64 | L1233 "answers from Enkaishū and north through Korea" | OK | |
| 49, 471 | L1236 "neither the railways nor the nitrogen" | OK | Pakchon ox-carts, forearm burn also there |
| 674 | L1238 "renunciation of claims in Korea" | OK | PROPOSED |
| 65 | L1241 "not make it a protectorate" | OK | |
| 409, 464 | L1265 "Pyongan's roads, magistrates and grain" | OK | also "Japan's army never learns of David Kahale" (Must fix 2) |
| 119 | L1419 "Saionji recommends Hara Takashi" | OK | autumn 1918 |
| 111 | L1455 "a Chinese brigade on the Chinese Eastern Railway" | OK | "March 1918 precedent" (line 117) not on this line |
| 17, 502 | L1464 "moves west from Urajio" | OK | "through Chinese-owned Manchuria" |
| 497 | L1555 "Every word is true" | OK | |
| 310, 410 | L1606 "with a legation in Tokyo" | OK | |
| 19, 68 | L1702 "independent Korea's rice kept off Japan's market" | OK | a clause in CR-088's culture paragraph, but present |
| 68 | L1809 "commercial rice in modest amounts" | OK | PROPOSED (CR-085); also the Yalu clause |
| 532 | L1823 "quarrel at Wanbaoshan" | OK | |
| 410, 535 | L1849 "contracts it already holds for Formosa's and Korea's crops" | OK | not in L1953's schedule (Must fix 3) |
| 527 | L1871 "The Senate refuses him leave" | OK | reasons loosely paraphrased (Should fix 9) |
| 540 | L1959 "He reads the Realm's pledge aloud" | OK | |
| 541 | L1961 "No other signatory has ratified anything" | OK | |
| 535 | L2110 "accession to Article I by the states not at the conference" | OK | item 42 |
| 348 | L408, L665 (Methodists' college, case tables) | OK | accurate; the linkage is the problem (Must fix 1) |
| 535 | `CR-086` line 275 | OK | quoted exactly |
| 62, 83 | "`CR-074` F4 (line 268)" | WRONG LINE | F4 is line 181 |
| 786 | `CR-074` OPEN-1 (line 522) | OK | |

Preflight: only the expected structural errors (headings, fact-changes section, ledger lists) and 13 "not listed as a new commitment" warnings; no citation failures.

## Part D notes

- **T-2a** is correct (CR-086 D1; L1947 has the Concord undertake toward signatories). **T-2b** Case B is the stronger story; accept it only with Must fix 3 and 5. **T-6** needs reopening for Must fix 2. **T-9** is not resolved (Must fix 1): cut the scene rather than clean it. **T-3** is fine apart from the stale A-12 row. **T-7, T-8, T-10** are properly adapted to canon.
- **D-1:** 18 entries; 419 + 18 = 437 is correct. **D-2:** Itō c. 1916 fits L1419 (Saionji alone recommends Hara in 1918). **D-3:** 13 + 13 match the lists; fix the pledge row's party, `C-1932-THALASSIA` and the guard's end year. **D-4:** the Case B JSON `[]` is right; only prose and ledger change.

## Literary notes

- **Agency.** After 1916 Koreans win the turning points (Noguchi 1926, the assessor 1929, Wanbaoshan 1931, the rice line 1932). Before 1916 every hinge turns on a Pacifican hand (the company's volleys 1895, Victoria reading Min's letter 1905, creditor logic and Julian's advice 1916, Julian's ration protocol 1918). Two small changes would help: in 1895 Korean *Siwidae* officers hold the inner door with the company supporting; in 1905 the publication of Min's letters in Seoul makes Itō's draft untenable before Victoria reads it to Tokyo's envoy.
- **Motive.** Why does a trader show a foreign private his price books? Give it a trade reason: Kahale buying grain for Unsan's empty rice store (CR-092 A4).
- **Viewpoint.** The 1932 Korean win has no Korean scene on the page, since Cho is "in Seoul, not told". Put Cho on the page when the Assembly defines the figure in early 1932; then Julian reading that definition at Thalassia lands as a rhyme rather than an author's note.
- **Payoff.** L1947 already says "A contract's own commercial terms stand as written", so Julian's "acceptance" costs nothing. Make the provisioners' alternative explicit (leave Japan's Korean contracts off the schedule) so his choice registers as unspoken payment.
- **Repetition.** Two Suzhou refusals two months apart (Jambongan August 1895, Seoul October 1895) dull each other; tell one briefly.
- **Restraint.** The Yi Kang friendship has seven "understated" beats; cutting the D. K. letter improves both canon fit and restraint.

## Checked and fine

- Identities: Julian Thorne throughout; Daniel Vance and Madsen in Korea 1889–94, Daniel at Jambongan in August 1895, the 1895 captain unnamed and OPEN (registry, CR-091). Kahekili only via `CT-KALANIMOKU-HEIR`, betrothal in §33 before Yi Geon's 1931 marriage.
- Ages and dates: Julian b. January 1886, Carquinez 1900–03, Unsan February 1904 to spring 1905 by Chemulpo; Yi Kang 49 at accession; Cho 22 in 1905; Iaukea's Chiron years 1896–1903; Hara's cabinet autumn 1918 (L1419).
- Article I obligations and pledge described correctly; "nobody ratified on 1 August" (L1961) holds.
- Transit 1918–21 consistent in A-5, P-12, C8 and T-8, and with L1464 and L2100 item 37.
- Min Yeong-hwan premier 1905–20, d. c. 1924, consistent everywhere; Yi Yong-ik d. Seoul February 1907 consistent.
- Rice baseline consistent across A-1, the MODEL table, B0, S-2, S-13 and P-16; the table's arithmetic checks (about 0.65 for 1932).
- Assembly powers consistent across P-10, P-12, A-10, P-16 and `C-1916-KR-CHARTER`.
- The other three protected intents hold (never President, no abeyance, no extermination).
- Cho cannot learn of the 1904–07 seal; he knows only a Private Kahale (CR-092 A4), so "never learns where his figures went" holds.
- Korea outside the Concord; both fourth-crown refusals; 1923 (L1606, CR-090); Wanbaoshan (L1823); Kamchatka (L1757); Hong Gye-hun; Hiroshima; the Treaty of Chemulpo within L770's window; mixed panels on CR-088's model.
- Ledger and registry plan: every party ID exists. CR-080 is treated as unapproved everywhere except line 215.
