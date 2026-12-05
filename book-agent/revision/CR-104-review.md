# Fresh-Context Canon & Integration-Readiness Review — `CR-104.md` (Revision 4)

**Reviewed:** 5 December 2026. The reviewer worked in a separate session from the drafter. The candidate text was `CR-104.md` revision 4 at commit `c2c55d1` on `draft/cr-104`. It was checked against `master_storyline.md`, `character_bible.md`, `character_registry.json`, `commitments/data/ledger.toml`, `AGENTS.md`, `preflight.py` and `cr_facts.py`. The reviewer read the whole of `CR-104.md`, including the drafter's rationale in `A1.3`, not only the candidate storyline text.
**Author disposition:** accepted (5 December 2026, 16:01); all findings (`B1`, `S1`–`S4`, `M1`–`M9`, corrected `D-1`, and rebase onto `main` `d4a7797`) applied in Revision 5 (`D-8`) and verified resolved in `CR-104-review-2.md`.

## Verdict
**Not ready to integrate yet.** There is one blocker (`B1`), four should-fixes (`S1`–`S4`) and a rebase. A short revision 5 can fix all of them. The structure, the `D-7` clockwork and Case C hold up.

## Mechanical checks
- `preflight.py --draft CR-104.md`: 0 errors, 0 warnings. `cr_facts.py preview`: no fact changes declared.
- Every line anchor (`L1183`, `L1409`, `L1465`–`L1548`, `L1565`, `L1589`, `L1605`, `L1760`, `L1907`, `L2029`, `L2202`) and every quoted fragment matches the storyline text.
- The `C-1914-ENTENTE-LOANS` `more_quotes` string survives verbatim in `A3.1`.
- **The branch is one merge behind `main`.** It was cut from the CR-102 merge (`892fc52`); `main` now carries the CR-103 merge (`d4a7797`). The only storyline difference is `L1412` (Victoria in Tokyo), and the line count is the same, so every anchor stays valid. Rebase before integration.

## Blocker
**B1. `L2029` conflict: "the single time Pacifica uses food".** Canon `L2029` (CR-086) says the Realm "used food once, at The Hague in 1919, where Hoover decided where relief and credit went while a peace was being made". It names the autumn-1918 armistice offer as a *separate* act that the Food Article "would not have covered". CR-104 gets this wrong in three places:
- `A3.1` attaches "the single time Pacifica uses food to end a war and settle a peace" to the 1918 offer.
- `A1.1`'s "Canonical payoff" quotes `L2029` as "It used food once, at The Hague, to end a war and settle a peace, and swore in 1932 never to use it again". That sentence is not in the storyline.
- "Canon tensions: none" is therefore wrong. `D-1`'s approved wording ("locking in the single precedent behind… `L2029`") carries the same error.

**Fix (recommended):** drop the clause from `A3.1`. Rewrite `A1.1`'s payoff to cite `L2029` as written: 1918 is the armistice offer that `L2029` already names, and The Hague in 1919 is the "once". The author signs off the corrected `D-1` wording. The alternative is to amend `L2029` so that 1918–19 counts as one continuous use, but that reopens CR-086.

## Should fix
**S1. Kirill's 1924 title is a historical error, and it reaches the storyline.** Kirill declared himself Guardian of the Throne in August 1922 and Emperor on 31 August 1924. `A2` item 2 and the `A3.3` storyline text say "Guardian of the Throne in 1924", while `## Sources` correctly says "Emperor". Change the text to "proclaims himself Emperor in 1924", and say where he proclaims from (Coburg?), since Russia in this timeline is White.

**S2. "The Hetman's withdrawing German shield" contradicts CR-095.** `L1605` (APPROVED, CR-095) has the German garrisons staying "long enough to secure the 1919 transition", with Petliura's rising only after they leave. `A3.2` and `A1.2` say the shield is withdrawing in November 1918, while `A1.3` itself says the garrisons stay. Keep the current canon phrase, "under the Hetman's protection".

**S3. `A3.1` does not state its replacement scope.** `L1475` continues after the Ballin sentence with the whole CR-043 Hague mediation passage. `A3.1` shows only the first five sentences, so an integrator could replace the whole line. State: replace the opening through "…on 9 November."; keep the remainder of `L1475` unchanged.

**S4. Krivoshein's death date disagrees within the CR.** `A2` says "October 1921 death", while `D-5`, the OPEN list and canon `L1605` (CR-095) say "1921–1922" and "in Moscow". Either keep 1921–22 throughout or record October 1921 (in Moscow, not Berlin as historically) as a deliberate narrowing.

## Minor
- **M1.** `A3.2` says Europe's peace frees "the Black Sea and Baltic lanes", but `L1565` has the Baltic opened by "the peace of 1919". Suggested wording: "the Black Sea passage and, after the peace, the Baltic".
- **M2.** The 14 November entry has Kolchak back in Omsk and tags it *Hist.* He returned from the front only on 17 November. Re-tag it as a story change or move it.
- **M3.** The 10 November entry has Germany releasing Piłsudski. He was released on 8 November and reached Warsaw on the 10th.
- **M4.** Maria Feodorovna's refusal of Kirill is tagged *Hist.* on the grounds of the red-ribbon march and the marriage. She refused mainly because she would not accept that her sons were dead. In this timeline the bodies are buried in 1920, so the reasons given are story reasons; label them that way.
- **M5.** "Herbert Hoover's Food Administration" is the name of the US wartime agency and appears nowhere in canon, which says "the food lever, which Hoover administers". Use canon's phrasing.
- **M6.** Odessa–Kyiv is nearer 600 km by rail than 480 km.
- **M7.** `A1.3` contradicts itself on times. Item 2 times the arrests at 01:30–02:00 and the clockwork at 01:00–03:30, and both call them the "midnight arrests". Item 3 has Julian's reply arriving at 01:00–03:00 and the clockwork at 01:30–03:00.
- **M8.** Set piece 3's "Article 1922's two-thirds federal-lands clause" is garbled; read "the 1922 Charter's restoration clause". `A2` item 3's "re-elected in 1932" asserts a term that the OPEN list leaves undecided.
- **M9.** Lines in `A1.3` such as Kolchak's "Whose locomotives carry your credit from Vladivostok, General?" are epigrammatic. They are fine in a planning matrix, but run them through the declauding pass before drafting any page.

## Holds up
- **`D-7` clockwork.** The dual-clock arithmetic is correct: Hawaii was UTC−10:30 and Paris was on GMT in November 1918. It fits canon at `L1537`, `L1540` and `L1796`: the sheet kept "among his papers", the British telling Volkov in Harbin, and Kashevarov later showing it to Churchill.
- **Other anchors.** Hara's appointment matches `L1465`. Kiyoshi at Irkutsk and Julian at Thalassia match `L1511`. The 1892 southern cable matches `L1183`.
- **Case C** fits `L1605`. Crimea, Turkestan, Alash and the three hosts are all federal lands, and Wrangel, Kolchak and Tereshchenko are in their canon roles.

## To integrate
1. Issue revision 5 with `B1` and `S1`–`S4`, plus the minor fixes as wanted.
2. The author signs off the corrected `D-1` wording.
3. Rebase onto `main`.
4. Integrate.
