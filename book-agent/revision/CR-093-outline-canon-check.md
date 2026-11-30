# CR-093 outline, Revision 13 — fresh-context canon check

**Run:** 30 November 2026, evening, at the author's request, by a separate reviewer given only the outline (commit `b2d8cb0`), `AGENTS.md`, `master_storyline.md`, `ledger.toml`, the character registry and bible, and CR-074, CR-080 (outline), CR-081, CR-083, CR-085, CR-086, CR-088, CR-090, CR-091 and CR-092. The reviewer did not see `CR-093-outline-review.md` or the session notes. The main canon claims of the Must-fix list (CR-086 Article II's subject, L1959, L969, L1702, "Julian Vance") were spot-checked afterwards and hold.

**Preflight note (run before the review):** `preflight.py --draft` on the outline reports 32 errors and 7 warnings. Most are structural (an outline does not carry the CR template's `## Fact changes`, `## Canon tensions`, `## Decisions`, `## Sources` or the ledger lists); 23 storyline citations have no anchor phrase, and seven new ledger IDs in Part D are not yet listed as new commitments. All must be cleared in `CR-093.md` itself before its own fresh-context review.

**Author disposition (30 November 2026, 20:34):** "Yes that works for me, please write all the fixes for revision 14" — every Must-fix and Should-fix item is applied in Revision 14, together with the author's first-principles 1932 outcome (see `CR-093-outline-review.md`, Rev 14 disposition). One reviewer note was not adopted as written: `L1757` does name Tokyo, Seoul and Thalassia as joint overseers of the Korean contracts (PROPOSED, CR-085) beside Seoul's and Pacifica's consent (PROPOSED, CR-031), so outline line 292 was kept and given both.

## Verdict

The outline is thorough and most canon anchors hold (Unsan, the 1894 armistice, Enkaishū, Wanbaoshan, Kantō 1923, Daniel Vance's and Madsen's Korea years, Julian's age and dates). But its central 1932 payoff rests on a misreading: Article II of the Final Act binds only the Concord, so Korea has no Article II obligation to reserve against. It also has Julian read the wrong pledge on 1 August, and treats Korea's signature as touching only PROPOSED text when the storyline's signing order is APPROVED. Gojong's autopsy reproduces the structure of the canon account of Noe Ward's death closely enough to endanger the protected intent. There is one identity slip ("Julian Vance") and several citation and ledger gaps. All are fixable without changing the arc.

## Must fix

1. **Article II does not bind Korea** (outline lines 531, 533, 592, 624, 661, 683).
   - **Canon:** CR-086 l.275: "The Realm and Japan, as the Concord, undertake four things toward every signatory". Every Article II obligation in `ledger.toml` runs `by = "CROWN"`; CR-083 says the second article "binds the Realm only".
   - **Wrong:** "Article II binds Korea too: it could never embargo…" is false, so the famine reservation reserves against an obligation Korea never assumes. The France parallel also fails: France reserves on Article I, at signature.
   - **Fix:** put the 0.55 *koku* famine clause into the Korea–Japan rice contracts scheduled under Article II (L1849: Japan brings "the contracts it already holds for Formosa's and Korea's crops"), which the Concord, bound by Article II to honour scheduled contracts, accepts. Korea ratifies the Act together with the amended contracts. The landlords want Article II's protection; the farmers' party fights the schedule. This keeps the politics and the friendship test.

2. **Julian reads the wrong pledge** (lines 530, 548).
   - **Canon:** L1959 (APPROVED, CR-086): "He reads the Realm's pledge aloud" — the non-use pledge inside Article I.
   - **Wrong:** "reads the pledge never to withhold bread".
   - **Fix:** he reads the Article I pledge; since Korea also signs Article I, that pledge now runs to Korea, which keeps the image.

3. **Korea's signature changes APPROVED canon, not only a PROPOSED list** (lines 533, 683, `T-2b`).
   - **Canon:** L1959 gives the signers in order and is APPROVED (except the Confederacy and the Gulf Republic); L123 summarises the signing; L1895 (PROPOSED) says "Japan and China attend"; the ledger entry `C-1932-FINAL-ACT` lists its parties.
   - **Wrong:** `T-2b` says "No canon fact changes, because the list is PROPOSED."
   - **Fix:** write `T-2b` as a proper canon tension (Case A / Case B, with a JSON block) amending L1959 (Korea's envoy after China), L1895 (Korea attends) and L123. Name the envoy or mark him OPEN.

4. **Protected-intent risk: Gojong's autopsy** (lines 489, 547, 565, 626, 690).
   - **Canon:** L969: Noe's death "is the official account, certified by Victoria's physician"; "Her servants swear she was poisoned."
   - **Wrong:** the scene repeats that structure — poison rumours, a physician's certificate shaped at the sovereign's request, the true finding sealed — and so invites readers, by analogy, to suspect the 1888 certificate, which implicates Victoria's side. The outline's caution ("stays implicit") is not enough, because the parallel works without anyone stating it.
   - **Fix, one of:** (a) Seo signs his own unambiguous finding, and Julian's act is only to get it broadcast fast; (b) the Korean cabinet, not Julian, asks for the wording, and nothing is sealed; (c) move Julian's "deception by arrangement" (L1574) to something other than a death. In every case keep the 1919 file out of the Thalassia archive.

5. **Identity collision.** Lines 42 and 456 say "Julian Vance"; he is Julian Thorne. The Vance line (Daniel Vance; Jack Vance as CT-MARCUS-III) is a protected identity distinction in `AGENTS.md`.

6. **Min Yeong-hwan's premiership has two end dates.** Lines 461 and 625 give prime minister "1905–18"; lines 497, 588 and 625 have him retire once Gyeongbu is redeemed in 1920. Line 497 also counts him among the Assembly's "pragmatists", but under P-10 he is the Crown's minister, not a deputy. **Fix:** pick 1905–20 and correct the D1 row.

7. **Wrong citation and wrong reasons for the Senate's refusal** (line 520).
   - **Wrong:** cites L1116 (the Gulf's general measures) and gives "the nations' fear of dilution and the sufficers' count of mouths" as the reasons.
   - **Canon:** L1871 is the refusal of 700,000 British Columbians; its reasons are a settler dominion with "anti-Asian laws and unceded Native land" and Hawaiʻi's and the Philippines' delegations protecting their two-to-one majority. "Dilution" is the 1927 reason (L1660).
   - **Fix:** cite L1871 and give its own reasons.

## Should fix

- **Troop transit, 1918–21** (lines 10, 104, 107, 111, 200, 494). L1809's "Chinese line with Japanese transit rights" rests on the 1928 Treaty of Nanjing and cannot cover 1905–21. Canon for 1918 is L1464 ("The coalition moves west from Urajio"); Japanese troops cross China only "in transit on the line" under coalition command, i.e. the Chinese Eastern Railway. L2100 (item 37) leaves "the Yalu crossing's details" OPEN. **Fix:** cite L1241 ("China retains the Manchurian line with Japanese running rights") for 1905–28 and L1464 for 1918; make the Busan–Yalu route clearly secondary to Urajio, or list it as a tension. Line 104's quote "a Chinese brigade guards the Manchurian line" misquotes L1455 ("on the Chinese Eastern Railway").
- **"First deliberate truth-bending"** (lines 489, 547) overstates. Earlier cases in canon: the 1904 "false name and a false age on a public roll" (L1236); the 1909 atomic seal; Julian letting the Omsk coup begin in 1918 (CR-045). A 1919 lie also weakens CR-092's design, in which the falsified 1921 return "betrays the exact standard he kept at eighteen".
- **The Assembly's powers are inconsistent.** P-10 gives it consent to "taxes, loans and laws" only, but P-16 (line 531) has it ratify a treaty and P-12 a concession; P-14 #4 (line 517) has an "emergency Assembly" break the yen peg, while A-10 (line 147) gives that to the cabinet and the Bank of Korea; P-16 mentions "autumn yen/*won* parity bargaining" though the break comes in August. **Fix:** add treaties that carry charges, or laws, to the 1916 Charter's consent, and settle one decision path for the peg.
- **How Cho Man-sik knows** (lines 458, 532). The outline never says how Cho learns that Kahale was Julian, or that his ledger reached Urajio. The report is sent by Julian from Tokyo "during the Urajio peace" (L1265), not by Kahale in spring.
- **Authority** (line 463). "Victoria writes it into the article": Pacifica only witnesses the Treaty of Seoul. Have Pacifica's minister propose the clause and Seoul write it.
- **Missing tension.** L1702 (APPROVED, CR-088): "independent Korea's rice kept off Japan's market". A-1 sends 2.5–3.5M *koku* a year to Japan. Reconcile with L1809 and with CR-085's balance (crop 68.1M *koku* against need 68.4M).
- **CR-080 is not approved** (status "OUTLINE for discussion"). The outline treats E1, E2, X-3, X-4 and Part E as settled, and T-3 "endorses" an amendment to L1757 that nobody has made. **Fix:** CR-093 carries the L1757 amendment itself, with a JSON block, or L1757 stands.
- **Unsan as "Pacifican-chartered"** (lines 76, 657). L1168: "granted by Korea"; the ledger: "Concessionaire and term not stated"; CR-092 calls the guard "a licensed venture's". **Fix:** "a Korean concession worked under a Pacifican venture licence".
- **Ledger gaps.**
  - `C-1887-KR-GUARANTEE`: Russia is a guarantor; say what becomes of its guarantee after 1894 and after L1238's "renunciation of claims in Korea".
  - Missing loans (precedent `C-1904-JP-WAR-LOANS`, party SANFRANCISCO): the 1918–20 Gyeongbu railway bonds (Tokyo and San Francisco); the 1905 Gyeongui customs bonds; the 1899 Gyeongin company on Pacifican credit; the 1926–32 Northern Hydro bonds.
  - `C-1906-MANILA-SHANGHAI-CABLE`: A-6 links Korea to it, but D2 does not amend it.
  - The 1922 Unsan renewal needs `until = 1947`; the 1931 Wanbaoshan award is not recorded; the 1879 treaty's consular jurisdiction has no end date; the Article I and II entries need `owes` rows for Korea, not just `KR` added to `parties`.
  - Say whether `C-1905-KR-STABILIZATION` is a state loan (which needs a workbook row) or a private syndicate.
- **Consular jurisdiction under P-1** sits awkwardly beside CR-088's Edo model (mixed panels, "no consular court ever"). Say why Korea differs, or use mixed panels.
- **Naming:** "Hara Kei" (lines 112, 640) should follow canon's "Hara Takashi" (L1419).
- **CR-088 G-table** (line 520): G9 is "Sacramento, 1906". The intended rows are G8 (Korea independent) or G6 (the shortened victory of 1894); D4 should amend G8 rather than add a row.
- **D4 integration map** omits `character_bible.md` (which `AGENTS.md` requires to change with the registry and storyline), the registry count in `AGENTS.md` (419 → 433) and §37 (L123, L1895, L1959, L1961). L926 is in §21, not §16; L1849 is in §36. `CR-074 OPEN-1` is not in the storyline's unresolved list (L2048 ff.); it lives in CR-074 l.522 and the ledger's `open` note.
- **D3 tensions and fact changes.** The protected-intent audit covers one of the four intents. "Korea outside the Concord" is listed as protected intent but is ordinary canon. Every row says "Fact-linter impact: None", which understates: Itō dying c. 1916 instead of 1909, Queen Min dying in 1917, Min Yeong-hwan dying c. 1924 and Yi Un never being born belong in `## Fact changes` as `add_person` facts.
- **Citation form.** Most citations are bare `L####` without the required ("phrase"). `L268` (lines 55, 76) refers to CR-074 but preflight reads it as storyline line 268, a §6 heading.
- **Historical claims to verify.** Standard accounts make Hong Gye-hun the *Hullyeondae*'s regimental commander, not a *Siwidae* commander (lines 439, 638). Kang Ju-ryong's death is commonly given as 1932, not 1931 (line 639).
- **Victoria "in Seoul, 1899"** (line 562): canon does not put her there. Say how she travels, or deliver the scene through an envoy or a letter.

## Citation audit

| Outline line | Citation | Verdict | Note |
|---|---|---|---|
| 51, 340, 395, 417, 420, 560, 578, 700 | L770 | OK | |
| 52, 396, 420, 578, 701 | L810 | OK | the guarantee is "proposed" in canon; P-2 resolves it |
| 52, 139, 420 | L926 | OK | 701: it is §21, not §16 |
| 53, 397, 423 | L1011 | OK | |
| 54, 89, 200, 398, 432, 441, 476 | L1090 | OK | |
| 58, 112 | L1090 | OK | "no Governor-Generalship" is PROPOSED (CR-090) |
| 54, 397, 432 | L1092 | OK | |
| 56, 90, 104, 144, 191, 221, 301, 315, 400, 455, 584 | L1098 | OK | |
| 55, 399 | L1168 | OK | |
| 76 | L1168 | OVERSTATED | canon says "granted by Korea", not Pacifican-chartered |
| 57, 104, 401, 455 | L1233 | OK | paragraph is PROPOSED |
| 21, 57, 106, 401, 463, 496, 497, 530, 539, 584 | L1236 | OK | |
| 42, 456 | L1236 | OK | but the text says "Julian Vance" |
| 58 | L1238 | OK | partial ("renunciation of claims in Korea") |
| 58, 104, 111, 401, 461, 462 | L1241 | OK | |
| 57, 401, 456, 458, 463 | L1265 | OVERSTATED | "spring 1905 report"; canon: "during the Urajio peace", sent by Julian, not Kahale |
| 489, 539, 690 | L1555 | OK | |
| 226, 302, 356, 402 | L1606 | OK | |
| 462 | L1606 | OVERSTATED | supports the Tokyo legation only |
| 60, 71, 87, 88, 91, 196, 255, 282, 353 | L1627 | OK | |
| 60, 71, 88, 91, 196, 255, 282, 353 | L1794 | OK | |
| 61, 71 | L1755 | OK | PROPOSED (CR-085) |
| 62, 63, 182, 219, 225, 292, 354 | L1757 | OK | 292: canon names Seoul's and Pacifica's consent, not Tokyo's |
| 61, 72, 146, 196, 212, 251 | L1809 | OK | rice; PROPOSED (CR-085) |
| 104, 107, 111, 200 | L1809 | WRONG | Yalu transit under the 1928 Nanjing treaty used for 1905–21; use L1241 and L1464 |
| 62, 226, 300, 355, 402, 524, 525 | L1823 | OK | |
| 61, 218, 402, 527, 528 | L1849 | OK | PROPOSED (CR-085) |
| 520 | L1116 | WRONG | Gulf measures; should be L1871 |
| 520, 521 | L1660 | OK | |
| 520 | L1869 | OK | the fourth-crown request is PROPOSED |
| 520, 522 | L1871 | OK | line 520 misstates the Senate's reasons |
| 522 | L1861 | OK | |
| 528 | L2110 | OK | |
| 706 | L2100 | WRONG | item 37 (CR-081); OPEN-1 is not in the unresolved list |
| 125, 180 | L879 | OK | |
| 139, 204 | L806 | OK | |
| 226, 252, 303, 343, 357, 363, 370 | L1055 | OK | |
| 256 | L1042 | OVERSTATED | "coffee country" is not in the line |
| 324 | L990 | OVERSTATED | San Francisco dials from 1893; "most" telephones only by about 1910 |
| 340, 363, 444 | L408, L665 | OK | |
| 417, 577 | L768 | OVERSTATED | "no missionaries" is a policy; the PROPOSED 1868 treaty's stated terms differ |
| 325, 343, 632 | L77 | OK (weak) | a header note; prefer L885 |
| 325, 343 | L888 | OK | |
| 55, 76 | L268 | WRONG FORM | a CR-074 line, not the storyline |

## Part D notes

- **Cast.** No ID collisions: none of the 14 proposed CT- IDs exists, and all 12 cross-link IDs exist.
  - Missing from the cast: the Daewongun (on-page raid set piece); Sunjong (reigning emperor 1919–26); Yi Geon (the heir, with his own thread); Han Sang-ryong (the rail vote); Korea's 1932 envoy and the 1895 company captain (both as OPEN entries).
  - Missing cross-links: CT-KAIULANI-CLEGHORN (common Foreign minister from autumn 1931, signs last, would handle Korea's adhesion); CT-TV-SOONG (signs beside Korea); CT-YUAN-SHIKAI and CT-SAITO-MAKOTO (registered, historically central to Korea, given no canon role in the outline).
  - Kahekili's row: the registry already gives Kahekili a betrothal to "a princess of a collateral imperial house". State what Yi Geon's marriage counterweighs.
- **Ledger.** IDs fit the format and none collides. Each new entry needs a verbatim storyline `quote` and the label in force at it, so the storyline prose comes first. Parties KR, JP, CN, PAC, CROWN and SANFRANCISCO exist. `C-1919-HAMGYONG-CONCESSION` should carry `until = 1949` and `term_years = 30`. Korea is not a party to `C-1932-ADJUSTABLE-PARITY` and should stay out of it.
- **Tensions missing from D3:** Article II binds only the Concord; the APPROVED signing order at L1959; L1702 against A-1; L1464's route from Urajio and the OPEN Yalu crossing (item 37); the echo of L969 in the autopsy; CR-080 unapproved; the C-1887 guarantee after 1894; Itō's and Queen Min's changed death dates as fact changes.

## Literary notes

- **Agency.** Many of Korea's turning points pass through Pacifica: the company saves the Queen; Victoria stops Itō; the Assembly exists for San Francisco's sake; Julian floats the rail deal, sets the ration protocol and asks for the autopsy wording; Iaukea's mission advises on the Charter. Give Koreans at least one turning point won without Pacifica (A-9's dismissal of the customs assessor in 1929 nearly does).
- **Seo Jae-pil is overloaded:** 1884 exile, gadfly against the throne, constitutional drafter, and the physician the court trusts with the Emperor's body. The last sits badly with the first three.
- **Yi Kang's return in 1905** is unexplained while the Queen who kept him abroad lives until 1917.
- **Cho at Thalassia** needs a stated capacity, e.g. an Assembly delegate in the envoy's party.

## Checked and fine

- Julian's birth (January 1886), enlistment (February 1904), age 19 in spring 1905, nine years younger than Yi Kang; Yi Kang 49 in April 1926.
- Daniel Vance and Madsen in Korea 1889–94; Jambongan in August 1895 (CR-091, CR-074); the 1895 company under an unnamed captain.
- CR-074 F2: the guard ends after 1905, Korean officers replace it; the Suzhou article (D9) and the stand-down (L1092) are applied correctly.
- CR-092: the cover is sealed for 1904–07; the 1922 reading is public (L1555). The Cossack, culvert, quartermaster and dry-house details match L1236.
- Korea outside the Concord; the 1927 review at which Japan joins (L1660); Victoria opposing a fourth crown from Honolulu (L1861).
- 1923: legation plus radio, no massacre (L1606). Wanbaoshan before the guarantors (L1823).
- "Nobody else has ratified anything" (L1961) is kept by signature on 1 August and ratification in the autumn.
- No path to Julian as President, no throne abeyance, no extermination.
- The storyline hash `d6bd410` is current.
