# Fresh-Context Canon & Literary Review — `CR-091.md` (Revision 4)

**Reviewed:** 29 November 2026 (independent fresh-context adversarial reviewer; candidate text `CR-091.md` revision 4 at commit `5508bfc`, rebased onto `origin/main` `23930af` after `CR-090-R1`, audited against `AGENTS.md`, `master_storyline.md`, `character_bible.md`, `character_registry.json`, `canon_facts.toml`, `CR-074.md`, `CR-TEMPLATE.md`, `preflight.py`, `cr_facts.py`, and `lint_canon.py`).
**Author disposition (29 November 2026, 16:18):** `"I approve all bs and ss. I also approve d3 and d8 as well as cts 1 and 2. Please update to revision 5."` All findings below are worked into `CR-091.md` revision 5.

## Verdict
**Ready with revisions** *(six blocking findings `B1`–`B6`, seven substantive sharpenings `S1`–`S7`, and eight minor items `M1`–`M8` identified in Revision 4, all resolved in Revision 5).*

`CR-091` has an exceptionally strong dramatic and structural spine: moving the Vance lineage out of the Five into a three-generation Field / Pacific Companies family (Caleb → Daniel → Jack) restores the minimalist small-butterfly-effect elegance of Pacifica's divergence; Major-General Martin Kwong (`CT-MARTIN-KWONG`) is a deeply grounded 1915 Polytechnic Chief whose Taishanese-Californian outsider realism in Zhang Zuolin's Manchuria avoids every easy trope; elevating Anatoly Pepelyaev, Khamit Tokhtamyshev (verified historical 1908 Omsk Cadet Corps classmates), and Alimkhan Yermekov as hard, unsentimental martial/juridical peers turns the legacy 1921 Altai climax into the book's sharpest moral test (**Second Suzhou**).

---

## Blocking Findings (`B1`–`B6`) — All Approved & Applied in Revision 5

### `B1` — Five Missed `Vance` Polytechnic-Chief / Atomic-Key / 1919 Command Passages (`L75`, `L979`, `L1300`, `L1408` [×2], `L1504`, `L1670`) + Broken Internal Clauses
- **Defect in rev 4:** `## B` and `Tension 2` missed every 1915–27 atomic-key, Five-seat, and 1919 Siberian-command mention of `"Vance"` (`L75`, `L979`, `L1300`, `L1408`, `L1504`, `L1670`), plus broken clauses inside `L1440`, `L1485`, `L1490`, `L1516`, `L1520`, `L1535`, and `L1814`, and omitted Kwong's 1915–27 atomic/command arc from `A3`.
- **Applied fix (rev 5):** Added Kwong's 1915–27 atomic-key and Siberian-command arc to `A3`; added all six storyline lines, seven clause rewrites, `CR-050`/`CR-051` under `Tension 2`, and `CT-JULIAN`, `CT-ALEXANDER-KOLCHAK`, `The Five`, and `AGENTS.md` (`408 -> 412`, `L96`, `L100`, `L108`) to `## B`.

### `B2` — Daniel Vance's 1885–1914 Chronology & `CR-074` / `CR-042` Collisions
- **Defect in rev 4:** Contradiction between pre-Act Keelung (1885) and "joining" after Oct 1887; 1-year 1888 Sacramento school vs. spring 1888 Korea; zero friction at Silas's school right after Donner; and an unlawful 1910–14 Huludao Company garrison (`CR-042` `L1338`).
- **Applied fix (rev 5):** Made Daniel a pre-Act licensed company man at Keelung (1885), returning for Donner Pass (Oct 1887), re-engaging as a prior-service veteran under the 1888 Act through Sacramento's officers'/conversion course (refusing Silas's hand, honouring `CR-074` K7), drilling Korea (1889–94, standing down 1894 per `L1088`), serving in North Borneo (1895–99), and serving as unarmed railway surveyor/construction supervisor for the Huludao Harbour Trust (1910–14).

### `B3` — Hard OTL Leak & Event Conflation in Set Piece 1 (North Borneo)
- **Defect in rev 4:** Referenced a nonexistent *"British North Borneo Company agent"* in 1898 Palatan, contradicting `CR-029` / `CR-074` Part M (`L1147`: Pacifican Borneo company under William Cowie; village-burning refusal at Jambongan in August 1895; Palatan peace in April 1898).
- **Applied fix (rev 5):** Scrubbed all OTL company wording; made Daniel Vance *"the captain of 1895"* at **Jambongan (August 1895)** (closing `CR-074` M8's `OPEN`) refusing the Pacifican Borneo company resident's village-burning order, then escorting **William Clarke Cowie's** April 1898 **Palatan** peace (`L1147`) with authentic Sabah *sirih*/*kubu*/*batu sumpah* protocol (`M1`).

### `B4` — Hard Canon Clash in Set Piece 7 (Armed Company Riflemen at Huludao/Mukden, Autumn 1931)
- **Defect in rev 4:** Armed Pacific Company garrison at Huludao violated `L1944` (*"None of the chartered districts abroad has them"*), `L1338`, `L1541`, and `CR-074` D10.
- **Applied fix (rev 5):** Made Jack Vance **unarmed senior rail-and-port superintendent for the Huludao Harbour Trust / Concord transit board** under Chinese sovereignty (with Zhang Xueliang's Chinese railway police behind the perimeter fence), stepping onto the frozen ballast unarmed against the Restoration officers' drawn pistols.

### `B5` — Live `lint_canon.py` `[death]` Failures (`L260`, `L357`), Defective `Tension 1` Regex, & `born_approx`
- **Applied fix (rev 5):** Reworded `Tension 3` (`"fell in December 1919"`) and `## Sources` (`"Tokhtamyshev's historical December 1919 fate"`); moved the tightened `Tension 1` `add_forbidden` regex (`gas massacre[^.\n]{0,45}Altai|Altai[^.\n]{0,45}gas massacre|gasses[^.\n]{0,30}(?:Japanese )?prisoners`) into `## Fact changes` with zero self-hits in `CR-091.md`; added `"born_approx": true` on `CT-KHAMIT-TOKHTAMYSHEV`.

### `B6` — Chronology, Geography & Canon Slips in Set Pieces 2, 3, and 5
- **Applied fix (rev 5):** Established Daniel left a spare survey chain with the Siberian railway board on his 1916 passage west (Set Piece 2, dated late Aug / early Sept 1918); corrected Omsk coup actors to **Colonel Volkov's Siberian Cossack officers** (`L1476`, `L1479`) and Kwong's timetable to **"twelve pairs of trains a day into Omsk and thirty west of it"** (`L1448`) (Set Piece 3); moved the reunion toast from Kronstadt to **Omsk in summer 1920** using `CR-076`'s earned cup (`L889`) with tea/kumiss for Tokhtamyshev, and clarified detached Tomsk/Alash brigades railed south to Zelenodolsk (Set Piece 5).

---

## Substantive Findings (`S1`–`S7`) & Minor Polish (`M1`–`M8`) — All Approved & Applied in Revision 5

- **`S1`:** Added `CR-074` D9's home-trial teeth (*"A captain who obeys such an order is tried at home"*), `D13` capitulation-vs.-state-Corps clarity, and sapper clearance of the mined north culvert before 04:00.
- **`S2`:** Clarified Kwong's headquarters/logistics staff command is pure **Bench**, distinct from frontline combat command under fire.
- **`S3`:** Placed Kwong's atomic key accurately above/beside the Council of the Seal (`L1408`, `L1926`), sanctioning Article I alongside Julian and entering Szilárd's dissent honestly into the sealed roll.
- **`S4`:** Aligned R1/R2 approval tags cleanly across `D-1`–`D-8` and `Canon tensions 1–3`.
- **`S5`:** Grounded Jack's May 1932 assassination at **Huludao/Mukden** (retiring *"headquarters guards"* on `L1848`) and dated his California burial to **late May / June 1932**.
- **`S6`:** Added Daniel Vance's terse, unforgiving 1921–22 kitchen-table silence bridging Altai to Huludao 1931.
- **`S7`:** Updated `CT-MARCUS-III`'s working birth (`c.1880 -> c.1888`) in `## B` and added `CT-VANCE-SURVEYOR` (`born: 1858, born_approx: true`) and `CT-MARCUS-III` (`born: 1888, born_approx: true, died: 1932, died_month: "May"`) to `## Fact changes`.
- **`M1`–`M8`:** Applied Sabah ethnographic accuracy (`M1`), late Aug/early Sept 1918 Semipalatinsk dating (`M2`), Kolchak age-lint hardening (`M3`), summer-1920 Omsk earned cup (`M4`), O.S./N.S. Altai Railway opening date (`M5`), `AGENTS.md` `408 -> 412` checklist (`M6`), and Jack's brief pre-1912 meeting with ageing Silas *"with pity"* at Sacramento (`M7`, preserving `L1976`).
