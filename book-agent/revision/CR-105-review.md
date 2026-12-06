# Fresh-Context Canon & Integration-Readiness Review — `CR-105.md` (Revision 3)

**Reviewed:** 6 December 2026
**Draft:** `book-agent/revision/CR-105.md` (Revision 3) on branch `draft/cr-105`
**Baseline commit:** `62b39e1a52ced27b343e833b763c5549bc29075b` (`62b39e1`, cleanly rebased `0` behind / `4` ahead of `origin/main` at `edef700`)
**R5 independence & coverage disclosure:** Fresh-context review conducted in an isolated session with no access to writer notes, drafting transcripts, or earlier revision reviews (`CR-105-review.md` was not read). Covered: `AGENTS.md`, `docs/authority-and-scope.md`, `docs/success-contract.md`, the entirety of `book-agent/revision/CR-105.md`, all 18 replacement targets and surrounding label scopes in `book-agent/revision/master_storyline.md` plus storyline knock-on passages, `book-agent/revision/character_bible.md`, `book-agent/revision/character_registry.json`, `book-agent/revision/canon_facts.toml`, `book-agent/revision/change_requests.json`, `commitments/data/ledger.toml`, `book-agent/revision/CR-089.md`, `book-agent/revision/CR-091.md`, `book-agent/revision/CR-092.md`, and `book-agent/revision/CR-101.md`. Read-only audit; no files were modified.
**Author disposition:** pending.

---

## Verdict

**Ready after fixes** (1 Blocker, 3 Should-fix items, 5 Minor items), plus explicit author sign-off on `D-14`–`D-17` before integration.

Revision 3 is narratively cohesive, emotionally grounded, and mechanically clean on its automated checks. The additions of Lydia Mercer (`CT-LYDIA-MERCER`), the elder daughter's `CR-089` examined-chef path, and Tate's three silences interlock cleanly with `CR-089`, `CR-091`, `CR-092`, and `CR-101`. One real label-scope/attribution bug at `L1733` blocks direct integration, and three targeted continuity/chronology/prose fixes should be applied before merging.

---

## Mechanical checks

- **Git state & rebase:** `HEAD` is `62b39e1a52ced27b343e833b763c5549bc29075b` (`draft/cr-105`, matching `origin/draft/cr-105`). `git merge-base --is-ancestor origin/main HEAD` exits `0` (`0` behind, `4` ahead of `origin/main` at `edef700`). Working tree is clean.
- **`book-agent/revision/preflight.py --draft book-agent/revision/CR-105.md`:** exits `0` — `0 error(s), 1 warning(s)` (the expected pre-integration registry warning: `CT-LYDIA-MERCER is added under Fact changes and is not yet in character_registry.json; both must land in the same commit`).
- **`book-agent/revision/cr_facts.py preview book-agent/revision/CR-105.md`:** exits `0` — current canon lint is clean (`4 files checked`); draft lint reports `10 findings in 1 file`, all expected `[id] unknown character ID CT-LYDIA-MERCER` pending same-commit creation in `character_registry.json`.
- **Verbatim target & ledger simulation:** Simulating all 18 replacement blocks of `## B. Replacement text` in memory against `book-agent/revision/master_storyline.md` confirms `18/18` anchors and `Replace:` strings match uniquely (`line_matches=1`, `file=1`). All `commitments/data/ledger.toml` quotes and `more_quotes` on touched lines (`C-1882-MILITIA`, `C-1887-LIFE-INLAND`, `C-1888-LABOUR-LAW`, `C-1888-COMPANIES-ACT`, `C-1906-SILAS-RENUNCIATION`, `C-1907-JP-RENEWAL`, `C-1927-PROVISIONAL`, `C-1927-CONCORD`, `C-1927-CONCORD-EXEC`, `C-1932-CONCORD-RENEWAL`, `C-1932-CALEDONIA-GUARANTEE`) remain unbroken.
- **Registry / ID / name collision audit:** `book-agent/revision/character_registry.json` currently holds `484` dossiers (`463` active/provisional, `6` retired). `CT-LYDIA-MERCER` is unique across `character_registry.json`, `canon_facts.toml`, and `character_bible.md`. No other `Lydia` exists in canon; `Mercer` appears only once in `master_storyline.md` at `L809` (`**[PROPOSED]** Mercer-style parties`, historical Asa Mercer's emigration parties), and `## Fact changes` properly omits bare `"Mercer"` from `aliases` (`["Lydia Mercer", "Lydia Pruett"]`), avoiding false linter matches.

---

## Blockers

### B1. `L1733` (`## B`, lines 221–229) stamps `**[PROPOSED — CR-092]**` onto `CR-022` and core approved `CR-021` canon (`R1`)

`CR-105.md` proposes replacing:

> `**[PROPOSED — CR-092]** Nor does either mention the copy of the siding ledger he keeps. His bloc splits`

with:

> `**[APPROVED — CR-092, CR-105]** Nor does either mention the copy of the siding ledger he keeps. **[PROPOSED — CR-092]** His bloc splits`

In `book-agent/revision/master_storyline.md` `L1733`, the sentences after `Nor does either mention the copy of the siding ledger he keeps.` are:

> `His bloc splits and he abstains. Julian accepts a five-year first term instead of ten, quota review at renewal, Pacifica's delegates chosen half by each chamber and a Polytechnic audit reported to the Senate. The constitutional case at Monterey is mooted before judgment. The legal cure gives the friendship institutions that can outlast it.`

None of those four sentences came from `CR-092`:
- `His bloc splits and he abstains.` entered with `CR-022` (originally under `**[PROPOSED — CR-022]**`, though `character_bible.md` `CT-HARLAN-TATE` already summarizes `abstains in 1928` as settled `CR-022` canon).
- `Julian accepts a five-year first term instead of ten...` through `...can outlast it.` is **core approved `CR-021` base canon** (in `master_storyline.md` since the initial `CR-021` rev 9 publication and quoted in `commitments/data/ledger.toml` under `C-1927-CONCORD` and `C-1927-CONCORD-EXEC` as `CANON`). It was only swept under `**[PROPOSED — CR-022]**` and later `**[PROPOSED — CR-092]**` because earlier insertions lacked a closing label.

Actively inserting `**[PROPOSED — CR-092]**` in front of `His bloc splits` misattributes both `CR-022` and approved `CR-021` constitutional settlement to `PROPOSED — CR-092`.

**Fix:** Expand the `L1733` replacement target by one sentence and restore the true provenance labels:

> Replace: `**[PROPOSED — CR-092]** Nor does either mention the copy of the siding ledger he keeps. His bloc splits and he abstains. Julian accepts`
>
> with: `**[APPROVED — CR-092, CR-105]** Nor does either mention the copy of the siding ledger he keeps. **[PROPOSED — CR-022]** His bloc splits and he abstains. **[APPROVED — CR-021]** Julian accepts`

*(If the author explicitly approves `His bloc splits and he abstains.` alongside Tate's 1928 abstention, change `**[PROPOSED — CR-022]**` to `**[APPROVED — CR-022, CR-105]**`; in either case, restore `**[APPROVED — CR-021]**` before `Julian accepts`.)*

---

## Should fix

### S1. `L901` (`## B`, line 119) introduces gambling as *"a second gift"* before `L903` introduces the first gift

At `L901`, `CR-105` inserts:

> `He has a second gift, which his father never had, and at private tables he playacts Elias's high-stakes life in a country already conquered and measured.`

Silas's first gift—commanding frightened men under fire and remembering names (*"Frightened men stand when he is with them, and he does not forget a name: the gift his father had before power"*)—does not appear in `master_storyline.md` until `L903`, two paragraphs later. Reading `master_storyline.md` sequentially, *"a second gift"* has no antecedent (and immediately follows his failing the mathematics exam).

**Fix:** Drop *"second"* at `L901` (*"He has a gift his father never had..."*) and tie the pair together at `L903` (*"His other gift is the one his father had before power: frightened men stand when he is with them, and he does not forget a name."*).

### S2. `R4` contemporary-actor anachronisms in 1881–1882 (`A7` line 104, `## B` `L901` line 119, `L2073` line 289): *"the crown"* / *"the throne"* and *"county commissioners"* before 1887–1888

In `A7` (line 104) and `## B` `L901` (line 119)—both set at the ~1881 marriage and 1882 Commissions Board failure—Silas and Lydia *"want the crown"* (and `L2073` says *"wants him on the throne"*), while `A7` line 104 has Lydia pressing him in 1882 to *"cultivate examined officers and county commissioners"*.

In 1881–1882:
1. Pacifica is still the **Confederation of Pacifica** under a life **Providentor**. There is no Pacifican crown or throne yet: in June 1884 (`L903`) the old army's men offer Sherman *"the state after the founder"*, and in December 1886 (`L960`) Victoria strikes Elias's draft crown article because *"the members' men took a life Providentor, not a king."* A future crown enters public politics only with the 1887 Constitution's regency article and the 1907 Act of Settlement.
2. The 124 **county Commissioners** are created by the 1887 Constitution and take up their counties in **1888** (`L975`, `L1035`).

**Fix:** In `A7` and `L901`, frame their 1881–1882 ambition around **Elias's succession / the state after the founder** (which becomes **the crown** under the 1887 regency and is what Silas renounces in 1906), and place Lydia's cultivation of county Commissioners in the regency years from 1888 onward. Adjust `L2073` similarly (*"wants him to succeed his father"* or *"wants him on the future throne"*).

### S3. Prose and terminology tightenings in Revision 3's `## B` insertions (`L1374`, `L901`, `L2073`)

1. **`L1374` (`trades congress's roll` → `trades congress's register`):** `master_storyline.md` `L1116` (`CR-038`, `CR-089`) names the 1895 trades congress's list **"the register"** (*"the register of tradesmen who have passed the Polytechnic's trade tests"*), whereas **"the roll"** in `CR-092`/`CR-105` refers to the Pacific Companies' roll of deeds—which appears three sentences later in the very same `L1374` paragraph (*"Each January since 1889 he had read the roll at Sacramento"*). Using *"the trades congress's register"* matches `L1116` verbatim and eliminates the word collision.
2. **`L901` chronicle voice and 1885→1881 tense jump:** In `L901`, *"their two absolutisms lock into a mutual exhaustion"* reads slightly like an editorial/outline summary rather than narrative prose (`AGENTS.md`: *"Its prose must read as what happens, not as an edit memo"*), and moving from *"about 1885 a Sacramento house bars him"* to present-tense *"Before the examination he marries Lydia Mercer"* creates a brief chronological backtrack after `D-17` reordered the paragraph. Switching to past perfect (*"Before the examination he had married Lydia Mercer..."*) and rendering the deadlock in concrete action (*"when he will not open the books neither gives way: she polices his company and accounts to force him up the ladder..."*) aligns the Lydia block with the crisp chronicle register of the rest of `CR-105`.
3. **`L2073` sentence length:** The replacement stretches Silas's trajectory line to a 102-word single sentence with three semicolons, two em-dashes, and nine commas, burying Lydia Mercer in an em-dash parenthetical. Splitting it into two clean sentences (Silas's making, gifts, and marriage to Lydia; then Donner through 1912) will read far more cleanly in `# Major continuing character trajectories`.

---

## Minor

### M1. `CT-PASTOR-DAUGHTER` (Abigail Merritt) omitted from `C. Impact notes` and `F. Registry`
`CR-105` adds a substantive canonical action for Abigail Merritt (`A4` #7, `L1281`: selling Silas's 1879 Virginia City mine shares in the 1880s to endow the Sacramento mission school, triggering Lydia's lasting resentment). Add `CT-PASTOR-DAUGHTER` to `C. Impact notes` and `F. Registry` so her dossier in `character_bible.md` and `character_registry.json` records the endowment and her friction with her daughter-in-law.

### M2. `character_bible.md` `L2679` (`CR-092` note on `CT-HARLAN-TATE`) retains a stale `PROPOSED` tag
`C. Impact notes` properly targets `CT-HARLAN-TATE`'s main dossier (`L2437`), but `character_bible.md` `L2679` still reads `(**PROPOSED:** copied from Corporal Duarte's Sacramento veterans' lodge)`. Since `D-9` promotes that exact sentence at `L1611`, note `L2679` in `C. Impact notes` so both bible spots clear `PROPOSED` at integration.

### M3. Tanabe Makoto's 1906 rank in `A7` (line 106)
`A7` refers to *"Lieutenant Commander Tanabe Makoto"* in the December 1906 clause. In canon he is **Lieutenant** Tanabe Makoto in autumn 1906 (`L1308`) and **Lieutenant Commander** by the 1909 wedding (`L1374`). Use *"Lieutenant Tanabe Makoto"* (or *"Tanabe Makoto"*) in the 1906 sentence.

### M4. `## B` section ordering
Block 5 (`L993`) is listed after `L1037` and `L1039`. Moving `L993` between `L903` and `L1037` keeps `## B` in strict storyline line order.

### M5. Virginia City audition (`## D`, line 308) and `## Decisions` slang (`D-14`)
- In `## D`, *"had not looked at his cards since the second hand"* (playing blind from hand two until 3 a.m.) slightly edges back toward the superhuman Ungar-myth register declined under `D-4`; softening to *"scarcely glanced at his own cards"* (or explicitly attributing the claim to the silver men's barroom retelling) keeps the audition strictly inside `D-4`'s calibration.
- In `## Decisions` `D-14` (line 369), *"Fieldmaxxing"* echoes the author's chat shorthand cleanly, though replacing it with plain prose in the permanent decision table (as `A7` and `## B` already do) keeps the archival record uniform.

---

## Literary & R4/R8 check

- **Agency, motive, conflict, viewpoint:** Strong throughout. Silas is lifted out of flat failure without undercutting his canon limitations: his field leadership and private card-room reading feel earned, narrow, and costly. **Lydia Mercer** works particularly well because her motive is genuinely reasonable—coming from an old-school hospitality family bruised by frontier improvisation, loose credit, and unmeasured stores, her devotion to Pacifica's examinations, clean books, and standardization makes sense on its own terms, avoiding the trap of a cartoon shrew. The deadlock between two proud, unyielding people who both corrode each other inside a tidy Sacramento house gives the marriage tragic weight and mirrors Pacifica's institutional acceleration outside. Their elder daughter's `CR-089` examined-chef arc resolves the parents' quarrel silently in one of Pacifica's roughest Field arenas without turning sentimental, while Lydia's immaculate composure in the front pew in 1909—set directly against Tate staying away—is a crisp dramatic contrast. Tate's three silences (Donner, the siding ledger, the book of markers) deepen his Senate obstructionism without excusing his 1906 nativism.
- **Contemporary actors (`R4`):** Solid everywhere except the 1881–1882 anticipation of *"the crown"* and *"county commissioners"* flagged in `S2`. Knowledge boundaries hold cleanly: Silas never knows a true Donner report exists until 1912; Lydia never learns what happened at Donner; Tate knows what happened in the hut but signs nothing (`CR-101` `D-6`) and cannot know for certain in 1928 that Victoria knows, preserving the full tension of Julian's 1928 question (`L1733`).
- **No invention & protected intent (`R3`, `AGENTS.md`):** Clean. Noe Kaʻanoe Ward's death remains unproved; Julian is never President; no Hawaiian throne abeyance; no extermination campaign. The Virginia City sum remains unstated, gambling stays private without invented statutes, Lydia's death year stays `OPEN`, and the two daughters stay unnamed and unregistered—honoring `CR-089` `A15` (*"No invented chefs are named"*).
- **Canon tensions (`R8`):** `## Canon tensions` accurately reports `none`. No existing canon fact is silently bent or overwritten.

---

## Holds up

- **Surgical label scoping on 17 of 18 `## B` blocks:** Every block except `L1733` (`B1`) preserves surrounding `APPROVED` and `PROPOSED` boundaries cleanly—notably `L1039` (keeping the Suzhou withdrawal entry `PROPOSED — CR-092`), `L1374` (keeping `Both have now given up his crown.` `PROPOSED — CR-040`), `L1611` (keeping the festival date and Madsen's sealed copy `PROPOSED — CR-092`), `L1929`, `L1931` (both blocks), `L1953`, and `L1983`.
- **Chronology and age arithmetic:**
  - Silas (b. late 1851): 19 at New Orleans (1870), ~27–28 at Virginia City (winter 1879), ~29–30 marrying Lydia (~1881), 30 at the 1882 exam, 35 at Donner (Oct 1887), 37 at the first roll reading (Jan 1889), 55 at renunciation (Dec 1906), 57 at the 1909 wedding, 61 at death (winter 1912).
  - Lydia Mercer (b. c. 1859): ~22 at marriage (~1881), ~24–25 at elder daughter's birth (c. 1883–84), ~50 at the 1909 wedding, ~53 when widowed (winter 1912).
  - Elder daughter (b. c. 1883–84): finishes compulsory school at 14 (`L1037`) in 1897–98, apprentices in rough line kitchens (`CR-089` `A4`), passes the Polytechnic's post-1895 anonymous master cook's trade test by number in her early-to-mid twenties before hotel kitchens open to women in the 1910s (`CR-089` `A9` #3).
  - Harlan Tate (b. c. 1866, already `born = 1866` in `canon_facts.toml`): 21 at Donner (Oct 1887), 66 in July 1932 (`L1931`), retiring at 68 in 1934 (`CR-038`).
  - Hyrum Madsen (b. early 1854): instructor at Sacramento 1904–05, senior instructor from ~1910 (`L1037`), taking over the January festival roll reading from January 1913 after Silas's winter 1912 death (`L1039`, `L1611`).
- **Cross-CR alignment:** Cleanly compatible with `CR-074` (Sacramento school under inland command officers), `CR-076` (the earned cup and drink-at-the-table cue), `CR-089` (master cook's trade test, rough line kitchens, early women examined cooks, unnamed chefs rule), `CR-091`/`CR-092` (Madsen's independent habit of names, the roll of deeds, the siding ledger), and `CR-101` (Daniel Vance sole witness on Soberanes's true report, 1912 revelation, 1928 question).
- **`## Fact changes` schema:** `add_person` for `CT-LYDIA-MERCER` follows `cr_facts.py` exactly and uses collision-safe aliases.
- **Ledger stability:** All 11 commitments touching edited lines remain verbatim-intact with unchanged ledger status.

---

## To integrate

1. **Author sign-off:** Obtain explicit approval on `D-14`–`D-17` (note: `## B` currently writes `**[APPROVED — CR-105]**` on the Revision 3 insertions; if any item of `D-14`–`D-17` remains `PROPOSED`, match its local label to `**[PROPOSED — CR-105]**` per `R1`/`R2`).
2. **Revise `book-agent/revision/CR-105.md` (Revision 4):** Apply `B1` (`L1733`), `S1`–`S3`, and `M1`–`M5`, then re-run `book-agent/revision/preflight.py --draft book-agent/revision/CR-105.md`.
3. **Storyline edits:** Apply all 18 `## B` replacements to `book-agent/revision/master_storyline.md` and add a `**CR-105 integration:**` summary entry in the header list.
4. **Character docs (`484 → 485` dossiers):** Add `CT-LYDIA-MERCER` to `book-agent/revision/character_registry.json` (updating `stats`) and `book-agent/revision/character_bible.md`; update `CT-SILAS-CLAIMANT` (promoting the 1888 school line), `CT-HARLAN-TATE` (updating both `L2437` and `L2679` in `character_bible.md` and replacing `CR-101`'s unsettled-hut note), `CT-HYRUM-MADSEN`, `CT-KIYOSHI`, and `CT-PASTOR-DAUGHTER`.
5. **Register, facts, and `AGENTS.md`:** Close `CR-101`'s open item (`"Whether Harlan Tate was in the Donner hut in 1887."`) and add `CR-105` (with `"facts"` matching `## Fact changes`) in `book-agent/revision/change_requests.json`; run `python3 book-agent/revision/cr_facts.py apply CR-105` so `CT-LYDIA-MERCER` lands in `book-agent/revision/canon_facts.toml` in the same commit as `character_registry.json`; update `AGENTS.md` (`484 → 485` identities, remove `OPEN: whether Tate was in the hut.` from `CR-101`, add a `CR-105` summary paragraph).
6. **Synchronize & verify:** Run `python3 book-agent/revision/sync_master_storyline.py --write` and `python3 book-agent/revision/preflight.py --integration`, confirming all checks (storyline sync, canon lint, register facts, commitments ledger, character docs, and unit tests) pass cleanly before pushing.
