# Independent Fresh-Context Review — `CR-107` (Revision 3)

**Reviewer:** Independent fresh-context subagent (`a14925d6-f2b7-4ccd-83bb-b710b92daf47`), 7 December 2026. Given only `CR-107.md` (Revision 3), `AGENTS.md`, `docs/authority-and-scope.md`, and cited canon passages (zero writer notes or advocacy).

**Verdict:** `Revise then integrate`

No issue challenges the author's approved `D-1`–`D-11` direction, Protected Intent (Noe Ward's death remains unproved; Julian is never President; no Hawaiian throne abeyance; no extermination campaign), or `CR-086 T-6` (moral cost shown and never named). However, two integration-fidelity blockers and six should-fix items (including an internal contradiction on the Strict No-Five-POV Rule, Tier percentage arithmetic, and missed knock-on canon files) should be fixed in Revision 4 before integration.

---

## Blockers

- **`B1` — Missed knock-on passages in `master_storyline.md`, `character_bible.md`, and `character_registry.json` (plus non-verbatim `L2111`):**
  - `master_storyline.md` **`L2184`** (Unresolved #26, `CR-019 implementation`) still lists **`OPEN-019-10`** (*"OPEN-019-01–02, 07–08 and 10–13 remain: ... archive handling"*) as open. Because `CR-107` closes `OPEN-019-10`, `## B` must include an exact replacement for `L2184`.
  - `master_storyline.md` **`L2111`** (`CR-107.md` `L145`) gives only a summary instruction rather than exact replacement prose (unlike `L161`, `L1760`, `L1959`, `L2073`, and `L2172`). Supply verbatim replacement text so `D-11` covers all storyline edits cleanly.
  - `character_bible.md` and `character_registry.json` companion notes (`CR-107.md` `L149–150`) only cover `CT-CHRONICLER` and `CT-DAO`, missing five direct contradictions elsewhere in those files:
    1. **`CT-MARCUS-III`** (`character_bible.md` `L261` & `character_registry.json`): still says *"Before his death he sends the Chronicler the copper-bound parcel..."* (must become the Thalassia archive / Dao).
    2. **`CT-PAVEL-KASHEVAROV`** (`character_bible.md` `L1659`, `L1665` & `character_registry.json`): still says *"He gives the whole Petrograd file to the Chronicler"* and *"Hands the complete Petrograd file to the Chronicler in the spring of 1932"* (must become Dao at the Thalassia archive).
    3. **`character_bible.md` `L828–849` (`Perspective allocation` table):** still allocates POV to three members of the Five (`Logan Turner`, `Soberanes`, `Martin Lee`) and describes Dao's blind spot as *"The old Chronicler's grand certainty"* (`L847`, assuming a 1932 contemporary Chronicler); `CT-LOGAN-TURNER` (`L380`) also still carries an explicit `**POV:**` block.
    4. **`character_bible.md` `L862–863` (*Decisions requiring authorial resolution*, items 10–11):** still list Dao's gender/identity and the Chronicler's identity/witnessing credentials as unresolved.
    5. **`character_registry.json` `CT-CHRONICLER.links`:** still records `{"relationship": "associate", "to": "CT-DAO"}` and `{"relationship": "witness", "to": "CT-KEAWE"}`, both asserting 1932 contemporaneity retired by `D-1`.

- **`B2` — `L2073` replacement (`CR-107.md` `L143`) drops two existing hidden coverage comments (`CR-086 T-6` and `CR-106`) and places raw backticked CR markup into storyline prose:**
  - Current `master_storyline.md` `L2073` contains `<!-- CR-086: T-6, the closing clause cut -->` and `<!-- CR-106: spring 1932 handoff -->` alongside `<!-- CR-046: the Petrograd file -->`. `CR-107.md` `L143` drops both comments—removing the explicit `CR-086 T-6` anchor at the closing paragraph where `T-6` lives. Restore both hidden comments in `L143`.
  - `L143` writes `` Jack Vance's true Altai parcel (`CR-091`) `` directly inside narrative prose. Remove raw backticked CR IDs from storyline text and use the standard `<!-- CR-091: ... -->` / `**[APPROVED — ...]**` convention (`AGENTS.md` L13, L28).

---

## Should-fix

- **`S1` — Internal contradiction on the Strict No-Five-POV Rule (`D-6a`/`D-8` vs. Tier 4 pool at `L98`) and incomplete Five list (`L89`, `L105`, `L240`):**
  - The author explicitly asked to *"keep the five entirely outside the pov"* (`L38`) and moved Martin Lee's pre-1915 cameo (1899–1900) to Grace Wong (`L40`, `L98`, `L161`). Yet `L98` re-opens a pre-seat loophole in the Book I Tier 4 pool—*"young Logan Turner on a Mississippi ironclad only if kept pre-1887 (or observed via Silas/Elias)"*—and `L89`/`L105`/`L240`/`L242` hedge the rule to *"no Tier 1–3 POV"* / *"no sitting Five member"*.
  - The fallback *"(or observed via Silas/Elias)"* is also canonically off for 1861–65: Elias is in the West and Silas is aged 10–13 in Texas during Logan's 1861–65 New Orleans/Vicksburg/Mobile work (`character_bible.md` `L368–376` pairs Logan with **Marcus Vance I** in 1863; Silas only intersects Logan's mine field from a riverbank firing hut in autumn **1870**, `CR-105`). Remove Logan Turner from the Tier 4 POV pool and state cleanly that none of the Five hold POV in any tier (with Logan observed via Marcus I, workers/pilots, or Silas in 1870).
  - The parenthetical Five roster on `L89`, `L105`, and `L240` omits three approved Five holders: **William Randolph Hearst** (1887–1931, `CR-079`), **Edward L. Doheny** (c. 1907–1924, `CR-058-R1`), and **Walter Lippmann** (1931–, `CR-079`). Include all ten approved Five holders (or mark the list explicitly non-exhaustive while naming them) so `beats.json` cannot misclassify Hearst, Doheny, or Lippmann.

- **`S2` — Tier 1–4 percentage math and Sibert's 1927–1932 span (`L101–103`):**
  - **Book II (`L102`):** `~55–60% Core + ~18% Chronicler & Documents + ~20–25% Vignettes` sums to **98%** at both ends (`55+18+25=98`, `60+18+20=98`). Adjust to e.g. `~55–60% / ~20% / ~20–25%` (or `~57–62% / ~18% / ~20–25%`).
  - **Book III closing movement (`L103`):** States Vignettes approach `~50%` while Core POVs *"still hold half the pages"*—leaving `0%` for the `~15%` Chronicler & Documents layer. Clarify that Core POVs (`~35–40%`) + Chronicler/Documents (`~10–15%`) together hold the other half of the closing movement.
  - That same `L103` sentence lists **Sibert** among the characters carrying the *"final 1927–1932 movement"*, but in canon (`L1765`, `CR-051`, `CR-106`) Sibert retires immediately after the **October 1927** sea demonstration; qualify his presence to 1927.

- **`S3` — `## Fact changes` guardrails miss 1932 direct-handoff phrasing (`L211–228`):**
  - Guardrail 1 matches `master_storyline.md` `L2073` and `character_bible.md` `L400`, but misses every direct-handoff phrase in `master_storyline.md` (`L1959`, `L2073`) and `character_bible.md` (`L261`, `L1659`, `L1665`, `L847` *"old Chronicler"*).
  - Add a targeted forbidden pattern for 1932 direct handoffs to the Chronicler (e.g. `(?:south|parcel|Petrograd file)[^.\n]{0,45}to the Chronicler|sends the Chronicler|given the Chronicler|old Chronicler`), noting that `master_storyline.md` `L151`'s historical `CR-106 integration:` header uses *"handing the complete Petrograd file to the Chronicler in spring 1932"*—so either avoid hitting `handing ...` or check `lint_canon.py` against `L151` before applying.

- **`S4` — Chronology & Layer mismatches in the Tier 4 illustrative pool (`L98`):**
  - **Nishina Yoshio** is placed under *Book II (1887–1915)*, but in canon (`L1799`, `CR-050`) he enters Hetch Hetchy in **1922** (Book III).
  - **Ernest Everett Just (`Parchman Act → Moku o Loʻe`)** is placed solely under *Book II (1887–1915)*, but while the Parchman Act is **1911** (Book II), Just directs Moku o Loʻe from **1922** (`AGENTS.md` `L104`, Book III). Split or move the Moku o Loʻe half to Book III.
  - **Unnamed Tokyo Legation senior interpreter (`CR-103 D-17`)** is listed under Book II Tier 4 close-third POVs (`L98`), yet `CR-103 D-17` and `CR-107` `L84`/`L112` define him strictly as a **Layer 3 primary document** (1920s Legation recollections quoted uncorrected by the Chronicler). Keep him in Layer 3 rather than Tier 4 close-third.

- **`S5` — Stale status and decision labels inside `CR-107.md` (`L119`, `L184`, `L202`, `L207`, `L236`):**
  - `L184` (`## E Registry`) still tags Dao's approved full name **Đào Minh Lan / Lan Đào** as `` `PROPOSED` `` despite `D-4` (`L6`, `L61`, `L237`, `L247`) approving it.
  - `L119` (`## B Impact notes`) still reads `(all PROPOSED until author approval of D-1–D-11)` despite `D-1`–`D-11` being approved.
  - `L202` and `L207` (`## Canon tensions` #3 and #4) still read `*Recommendation:* **Case A**` rather than `*Decided:* **Case A**` (`D-10`, `L244`).
  - `L236` (`D-3`) calls Dao's birth year `OPEN`, while `L62` and `L247` call `c. 1906` `PROPOSED`; align cleanly as `c. 1906 PROPOSED; exact year OPEN`.

- **`S6` — Set piece #6 (`L162`, White Bluffs) omits Julian and pairs winter with salmon counts:**
  - In canon (`L1725`, `CR-051`, `CR-106`), Tesla and Szilárd press to shorten the cooling times, **Julian asks the Chief for a month**, and Sibert refuses **Julian** directly (*"then the device is a month late"*). Keep Julian as the interlocutor of the refusal (in person or by wire after Sibert's site inspection) so the thematic mirror of Julian's 1921 Altai break lands.
  - Columbia River Chinook salmon runs are spring/summer/autumn rather than winter; in **winter 1926–27** Sibert and the Wanapum observer would be checking the monthly Office of Public Measures **river-temperature / holding-pond discharge readings** (`L1646`) alongside the autumn baseline counts.

---

## Minor / Polish

- **`M1` — Book I opening date (`L1` vs. `L74`, `L101`, `L238`):** Title gives `1824–1932` (matching `master_storyline.md` §1, Elias born ~1824, Jackson County 1833, Taos 1834), whereas `A3`/`A4`/`D-5` give Book I as `1834–1887`. Clarify whether 1824–1833 is Chronicler/summary opening into 1834 Taos, or align Book I's header to `1824–1887`.
- **`M2` — Dao's French acquisition (`L62`) & Vietnamese address nuance (`L61`):** Raised in a literate clerk's/printer's household in **French colonial Saigon**, Dao would acquire working French *in Saigon* first and then gain modern civic/English schooling after moving north to sovereign Đại Nam (Hanoi/Huế), rather than *"picking up working French"* only in Hanoi. A short voice note that *"Dao"* (`Đào`) is her English-archive surname shorthand (`Lan Đào`) while Vietnamese peers would call her *Minh Lan* / *Lan* will also help `beats.json` and drafting.
- **`M3` — `L161` replacement prose (`L125`):** *"brief vignettes from the widening Pacific world"* sounds slightly like an editorial outline term inside `master_storyline.md` (`AGENTS.md` `L13`); phrasing like *"brief outside accounts from across the widening Pacific world"* reads more naturally as synopsis prose.
- **`M4` — Set piece #4 (`L160`, Maria's salon):** Canon (`L1850`) places Georgy's baptism at the Orthodox cathedral at Surugadai, not Maria's salon itself; mark Surugadai as `PROPOSED` for the salon or title the set piece *"The Russian Drawing Room in Tokyo"*.
- **`M5` — Book II / Book III 1915 boundary (`L75–76`):** Both Book II (`1887–1915`) and Book III (`1915–1932`) include 1915. Noting the exact narrative cut (e.g., Book II closing on Victoria's spring 1915 Tokyo mission and Soberanes's retirement, Book III opening with wartime finance/Sibert 1917/the Russian war) will keep `beats.json` crisp.

---

## Literary Assessment

Two-stage archival custody (`Dao` in 1932 → unnamed c. 2026 Neutral Belt Chronicler) is a genuine structural breakthrough. It resolves every chronological tension in one move (Victoria's posthumous journals, the 1947 second seal, the 1920s Legation recollections), roots the Chronicler's Plutarchan admiration and procedural blind spot (`CR-068 CH7`) organically in his spared European homeland, and turns `Đào Minh Lan` into an unforgettable quiet hinge—an outsider from Saigon and sovereign Đại Nam sealing Kashevarov's and Jack Vance's testimony in copper the very week Thalassia turns Huế's envoy away from the hall. Pairing the Strict No-Five-POV Rule with William Luther Sibert as the atomic outsider hinge is equally strong: keeping the Five opaque turns the chartered estates into an austere institutional organism observed across the council table, while Sibert's Alabama→Panama→Tsingtao→White Bluffs arc welds Hetch Hetchy and the Wanapum compact directly onto the sovereigns' moral spine without grafting on a separate physics thriller.

Two structural risks remain to manage explicitly when generating `beats.json`. First, Book III carries **9 Core POVs** (Victoria, Julian, Kiyoshi to 1920, Kaʻiulani, Jack Vance, Chiyo, Sibert to 1927, Keawe, Kashevarov) alongside a **40–50% Tier 4 Vignette ratio**; keeping the Anti-Hosseini Rule intact in the 1927–1932 final movement will require strict word budgets per vignette (~800–1,500 words) so Julian, Victoria, Jack Vance, and Kaʻiulani never feel displaced in the climax. Second, maintaining Ambient 2020s Restraint (`D-2`) without letting the Chronicler's quiet, unbombed Neutral Belt read as an implicit narrator verdict that Pacifica's 1932 order was "worth it" will require letting his 2020s sensory frame register alongside the unopened grievances (Cochinchina, France's reservation, the Altai, Petrograd) so `CR-086 T-6` stays genuinely suspended for the reader.
