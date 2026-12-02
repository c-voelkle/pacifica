# CR-094 (outline) — France and Its Empire: The Displaced Universalism (1843–1932)

**Status:** APPROVED (Rev 1 locked on author approval of `D-1`–`D-7`, 1 December 2026, 13:28). Compiled into formal `CR-094.md` (revision 1).
**Date:** 1 December 2026
**Branch:** `draft/cr-094`
**Modeled on:** `CR-093-outline.md` (Korea) and `CR-081-outline.md` (China).
**Model scope:** Lightweight standalone `MODEL` table in this CR (no changes to `finance/Pacifica_financial_model_1846-1932.xlsx` and no Python workbook rebuild).

> **Decision log — Rev 1 LOCKED (1 December 2026, 13:28):**
> - Author approved `D-1` through `D-7` in full: connected 4-act 19th-century progression (`D-1`); Vietnam Variant V1 — flipped 24 December 1885 Chamber vote → sovereign, Pacifica-aligned Đại Nam under Emperor Hàm Nghi [Tonkin + Annam] while France keeps Cochinchina [Saigon] + Cambodia, Siam keeps Laos, zero gun-running (`D-2`); New Caledonia Option NC-A — economic/industrial/nickel orbit under French sovereignty respecting `L1953`'s 10° S line (`D-3`); metropolitan postwar structure, Vosges–Meuse line, 1926/1929 San Francisco debt funding (~$0.90B uncut in 1932), ~$3.0B Poincaré gold hoard, standalone `MODEL` table (`D-4`); 1932 nuclear posture — no French pile yet, Madagascar betafite, Radium Institute school, Paribas/Norsk Hydro inquiries, end of reservation kept `OPEN` (`D-5`); 11 new registered people, registry `434 → 445` (`D-6`); new ledger commitments `C-1886-HUE-WITHDRAWAL` and `C-1926-FR-DEBT-FUNDING`, new party `VN`, keeping New Caledonia's private SLN/Calédonickel contracts outside `ledger.toml` (`D-7`).

---

## Method, Unifying Thesis, and Guardrails

### Unifying 90-Year Thesis (Approved in principle, `F-1`)
Across the novel's ninety-year span, France is not merely a defeated European debtor or a late-act holdout at Thalassia. It is the **older universalist republic**—the civilization whose language, law, engineering, cuisine, and *mission civilisatrice* once defined the global standard—repeatedly out-financed, out-lawyered, or quietly displaced by Pacifica's technocratic monarchy. Every major collision escalates the stakes from the Pacific rim into France's own European core:

1. **Maritime law & Pacific islands (1843–1858):** Honolulu gunboats (`Tromelin 1849`, `Perrin 1851`) vs. the 1843/1849 non-acquisition pledges → teaches Hawaiʻi's diplomats the legal-equality grammar of the 1858 Treaty of Edo (`L229`, `L314`).
2. **Continental flank & military prestige (1861–1871):** Napoleon III's Mexican empire and 1865 Confederate recognition → Pacifica backs Juárez lawfully, secures Baja California (1867), and after Sedan (1870–71) replaces France's military mission in Japan (`L622`, `L705`, `L716`, `L753`).
3. **Asian empire (1876–1886):** The Philippine Crown (1876) and Victoria's bloodless Keelung demonstration (1884–85, using Japanese-crewed ships trained after 1871!) strip Admiral Courbet of his Formosan lever after Lạng Sơn and Ferry's fall → **tests tipping France's historical 274–270 Chamber vote of 24 December 1885**, relieving Tonkin and Annam of French rule without a single Pacifican rifle sent to guerrillas (`Part B`).
4. **Engineering, markets & taste (1880–1914):** Victoria's 1889 buyout of Lesseps's collapsed Panama Canal (`L916`, `L1145`), the 1897 Truth of Labels Act rejecting French geographic *appellations* (`CR-089`), Pacifican pressure on Paris's Russian lending in 1905 (`L1244`), and the **1911 Nobel Prize to Marie Curie** while Carquinez stays silent (`L1342`).
5. **Europe itself (1914–1919):** Fighting on Pacifican credit (`C-1914-ENTENTE-LOANS`), then signing the bitterest peace of any Entente power at **The Hague (1919)**—no German indemnity, **no Alsace-Lorraine** (neutral Swiss-linked republic), Bohemia kept in Vienna's federation, naval parity below Germany (`L1441–L1454`).
6. **Science, ore & the 1932 holdout (1927–1932):** The autumn 1927 publication of Hillebrand's 1911 withdrawal (`L1701`, `L1971`) proves Carquinez watched Paris be crowned for an error; France seals **Madagascar's uranium ores** (`L1705`), hoards gold under Poincaré's stabilization, and at **Thalassia (1932)** enters the monetary settlement on gold (no credit, no debt cut), signs Article II, and becomes the **sole great-power holdout on Article I** (`L1925`, `L1971`).

### Hard Guardrails
- **Zero gun-running to guerrilla factions** (author rule, 1 Dec 2026): Pacifica never supplies arms, funds, or covert agents to insurgent or guerrilla movements in Vietnam, New Caledonia, or any French possession. Its 1867 rifles to Mexico go exclusively to Juárez's recognized constitutional republic (`L716`).
- **Protected Intents intact:** Noe Ward's culprit remains unproved; Julian is never President; no Hawaiian throne abeyance; no campaign of extermination.
- **1932 Horizon intact:** How France's Article I reservation ends—and whether the Franco-Russian / Union revanchist undercurrent (`L1957`) ever crystallizes—remains strictly post-1932 / `OPEN`.
- **Cost of empire shown, never named** (`CR-086`): Where Pacifica's commercial orbit operates inside French sovereignty (e.g., New Caledonia's nickel smelters running alongside the French *Code de l'Indigénat*), the contrast is shown concretely, not preached.
- **Strategic altitude outside the Pacific:** Syria/Lebanon, Morocco/Algeria/Tunisia, and French West/Equatorial Africa stay at clean strategic altitude (fiscal/policing weight, imperial continuity from `L1445`), with Madagascar elevated specifically for its uranium/betafite ores (`L1705`).

### Reference Works (Historical Baselines)
- **M** — Kenneth Mouré, *Managing the Franc Poincaré: Economic Understanding and Political Constraint in French Monetary Policy, 1928–1936* (1991): Poincaré stabilization, Bank of France gold accumulation (29B → 82–83B francs, 1928–32), and gold-bloc policy.
- **S** — Zara Steiner, *The Lights that Failed* (2005) & *The Triumph of the Dark* (2011): French postwar security, war-debt diplomacy (Mellon–Bérenger 1926/1929), Briand, Poincaré, Herriot, and Little Entente / Beneš.
- **T** — Keith W. Taylor, *A History of the Vietnamese* (2013) & David G. Marr, *Vietnamese Anticolonialism, 1885–1925* (1971): Philastre Treaty (1874), Harmand/Patenôtre Treaties (1883–84), Emperor Hàm Nghi & *Cần Vương* (July 1885), Phan Bội Châu, Phan Châu Trinh, and 1931 Indochinese demographics (~8.1M Tonkin, ~5.1M Annam, ~4.8M Cochinchina).
- **E** — Lloyd E. Eastman, *Throne and Mandarins: China's Search for a Policy during the Sino-French Controversy, 1880–1885* (1967) & Jean-Martin, *L'Empire renaissant*: Lạng Sơn (28 Mar 1885), Ferry's fall (30 Mar 1885), Courbet's Formosan blockade, and the 24 December 1885 Chamber of Deputies vote on Tonkin credits (274–270 *Hist.*).
- **A** — Robert Aldrich, *The French Presence in the South Pacific, 1842–1940* (1990) & Société Le Nickel archives: Honolulu (Tromelin 1849, Perrin 1851), New Caledonia nickel/SLN/Calédonickel (1930) & Tonkinese/Javanese labor, French Oceania / Makatea.
- **W** — Spencer Weart, *Scientists in Power* (1979) & BNP Paribas historical archives: Radium Institute (Marie Curie, Irène & Frédéric Joliot-Curie), Paul Langevin, Madagascar betafite (100+ tonnes, 1912–27), and Banque de Paris et des Pays-Bas (Paribas) shareholding in Norsk Hydro.

---

## A. Existing Canon Spine & The Connected 19th-Century Progression (1843–1914)

### A1. Fixed Canon Inventory (from `master_storyline.md` and `commitments/data/ledger.toml`)

| Span | Fixed canon anchor | Source |
|---|---|---|
| 1834–47 | The Colonel (Napoleonic *Champ d'Asile* exile) teaches Elias French (Plutarch, Vauban, Jomini) at Taos; hanged for treason April 1847 | `L157`, `L221`, `CT-FRENCH-MENTOR` |
| 1843–58 | 1843 Hawaiʻi declaration; 1849 French accession to California non-acquisition; French/British pressure in Honolulu shapes 1858 Treaty of Edo; 1856 Declaration of Paris reserved until 1919 | `L229`, `L314`, `L372`, `L1443`, `C-1848-UK-DECLARATION`, `C-1919-PARIS-ACCESSION` |
| 1865–71 | France & Britain recognize Confederacy (May 1865); French withdrawal from Mexico (1867) opens Juárez loan, rifles, Baja purchase; 1870–71 defeat opens Japan to Pacifican army mission | `L622`, `L705`, `L716`, `L753`, `L826` |
| 1880–89 | Sino-French War (1884–85) opens Keelung window; Soberanes & Kiyoshi protect coal trade after Ferry's fall without battle; Vance guards Keelung (1885); France begins Panama (1880), Victoria buys failed enterprise (1889) | `L804`, `L806`, `L879`, `L916`, `L928`, `L1009`, `L1145` |
| 1891–1914 | Pacifica bonds sold in Paris (`L914`); 1897 Truth of Labels Act rejects geographic marks (`CR-089`); French lending sustains Russia (1898–99) and Pacifican squeeze helps settle 1905 (`L1102`, `L1244`); Julian meets Clemenceau & Briand, helps settle Agadir (1911) (`L1312`, `L1314`); Marie Curie takes 1911 Nobel while Carquinez withdraws (`L1342`) | `L914`, `L1102`, `L1216`, `L1225–L1233`, `L1244`, `L1312`, `L1314`, `L1342` |
| 1914–19 | Entente loans from Pacifica (`C-1914-ENTENTE-LOANS`) & Japan (1917); French holdings of Pacifican bonds bought home; France pays Czechoslovak Legion & sends Janin to Omsk; Treaty of The Hague (28 June 1919): no indemnity, Alsace-Lorraine to neutral Swiss-linked republic, Bohemia federalized (Beneš stays in Paris), naval limits below Germany, keeps African & Ottoman gains | `L1423`, `L1431`, `L1441–L1454`, `L1478`, `L1499`, `C-1919-HAGUE`, `C-1919-ALSACE-LORRAINE`, `C-1919-BOHEMIA`, `C-1919-NAVAL-LIMITS` |
| 1920–32 | Mariveles assembles trucks for Saigon, Bangkok & Batavia (`L1786`); Mekong "comes last" among century grain sellers (`L1773`); autumn 1927 Hillebrand publication proves 1911 error, France seals Madagascar uranium (`L1701`, `L1705`); Paris gives *shibui* silk a 1928–30 season (`L1722`); Shanghai French Concession under Chinese courts from Feb 1930 (`L1831`); 10° S protocol runs Timor–155° W leaving French Oceania outside (`L1953`) | `L1701`, `L1705`, `L1722`, `L1773`, `L1786`, `L1831`, `L1953` |
| 1932 | Herriot's cabinet enters Thalassia Monetary Settlement on gold (no credit, no debt cut), signs Final Act & Article II, **reserves on Article I** (no Realm pledge, sits on Hague court bench); France's grievance, Russia & Union revanchists flagged as postwar shadow; pile & end of reservation `OPEN` | `L1923`, `L1925`, `L1947`, `L1957`, `L1969–L1975`, `L1987`, `C-1931-HOOVER-MORATORIUM`, `C-1932-THALASSIA`, `C-1932-FINAL-ACT`, `C-1932-ARTICLE-II` |

---

### A2. The Connected 19th-Century Progression (Four Acts, One Cause-and-Effect Chain)

Instead of isolated episodes, `CR-094` binds the 19th-century touchpoints into **four causally linked acts** showing how each French setback directly creates the instrument of the next:

1. **Act I — Gunboats Teach the Law (1843–1858: Honolulu → California → Edo)**
   - *Hist.:* After the 1839 Laplace convention and 1846 treaty, Admiral **Louis Legoarant de Tromelin** occupies and sacks Honolulu Fort in August 1849 (confiscating Kamehameha III's yacht to Tahiti), and Commissioner **Émile Perrin** returns aboard the *Sérieuse* in February 1851 with ten renewed demands on tariffs, brandy, and consular juries.
   - *Connection:* France had signed the 1843 Hawaiʻi declaration and acceded in **1849** to Britain's California non-acquisition pledge (`C-1848-UK-DECLARATION`) to keep Britain and the United States off the coast—yet simultaneously practiced gunboat capitulations in Honolulu. That contradiction is **the direct school** that sends Hawaiian negotiators into the **1858 Treaty of Edo (`L314`)** determined to write mixed panels and fixed sunset dates into Pacifica's diplomatic grammar, while the Confederation refuses the **1856 Declaration of Paris (`L372`)** to keep privateering as a poor republic's counterweight to European squadrons.

2. **Act II — The Continental Counter-Empire Collapses and Hands Over Japan (1861–1871: Mexico → Confederacy → Sedan)**
   - *Hist. + Canon:* Napoleon III attempts a grand Latin, Catholic counterweight on the Americas' rim: installing **Maximilian** in Mexico (1864) and joining Britain in recognizing the **Confederacy (May 1865, `L622`)**—trying to fence in both the Union and the Pacific Confederation.
   - *Connection:* Pacifica answers without a war of aggression: as Prussia rises in Europe and France pulls back in **1867**, Pacifica recognizes **Benito Juárez's lawful constitutional republic**, lends on Sonora customs, ships rifles south to the Mexican state, and purchases **Baja California** (`L705`, `L716`). Napoleon III's gamble leaves Pacifica with a secured southern flank—and three years later **Sedan (1870–71)** finishes the Second Empire, ends France's military mission in **Meiji Japan**, and hands Japanese army instruction to **Pacifica (`L753`)**. *That 1871 handover is what builds the Japanese-trained, Pacifican-designed naval partnership waiting off Formosa fourteen years later.*

3. **Act III — The Asian Door Slams Shut at Keelung and Paris (1876–1886: Manila → Keelung → The Tonkin Vote)**
   - *Hist. + Canon:* Shut out of the Rhine after 1871, the Third Republic under **Jules Ferry** pivots to Asia—seeking to expand Napoleon III's southern foothold (**Cochinchina/Saigon**, taken 1858–67, and **Cambodia**, 1863) northward across **Annam and Tonkin** to the Chinese border and Formosa's coal.
   - *Connection:* France runs straight into the architecture Pacifica built in Acts I–II: the **Philippine Crown (1876)** sits 400 miles across the South China Sea from Đà Nẵng and Huế, and when Admiral **Amédée Courbet** blockades **Keelung** in 1884–85 to force China to sign away Tonkin, **Victoria** sends **Soberanes** and **Kiyoshi** (commanding Japanese-crewed ships born from the 1871 shift!) plus Daniel Vance's Pacific Company to protect Keelung's coal **without firing a shot** (`L804`–`L806`, `L879`). Stripped of its Formosan hostage after **Lạng Sơn** and **Clemenceau's** toppling of Ferry (30 March 1885), France hits the **December 1885 Tonkin credit vote** (tested in full in `Part B`).

4. **Act IV — The Isthmus, the Bottle, the Bourse & the Prize (1880–1914: Panama → Labels → Russian Bonds → Curie)**
   - *Hist. + Canon:* Even as Asia narrows, France bets its engineering prestige on **Ferdinand de Lesseps's Panama Canal (1880–89)**—its last bid to own the hinge between Atlantic and Pacific. When yellow fever, sea-level hubris, and corruption bankrupt the *Compagnie Universelle* in **February 1889**, **Victoria's regency buys the wreckage** (`L916`, `L1145`), completes it on a lock-and-lake design with mosquito control (opening 1900), and leaves Paris to endure the **Panama Scandal**—cementing a bitter French conviction that Pacifica bought French blueprints and dead engineers' labor for pennies.
   - *Connection into the 20th century:* From 1897 onward the rivalry moves from territory to **standards, capital, and science**: the **1897 Truth of Labels Act** (`CR-089`) rejects France's Madrid Agreement (*appellations*) in favor of measured disclosure; Paris still lends heavily to Russia (`L1102`) and buys Pacifican champion bonds (`L914`), only for **Pacifica's 1905 financial squeeze on French lending** to bring Witte to terms at Urajio (`L1244`); Julian charms **Clemenceau** and **Briand** in Paris and helps broker **Agadir (1911)** (`L1312`, `L1314`); and in that very same year, **Marie Curie's school takes the 1911 Nobel Prize in chemistry** (`L1342`) while Carquinez withdraws in silence—planting the fuse that detonates in autumn 1927.

---

## B. Counterfactual Stress-Test: Vietnam & New Caledonia (1885–1932)

### B1. Vietnam Counterfactual — Testing How France Is Relieved of Vietnam Without Gun-Running

#### Historical Baseline (*Hist.*, T, E)
- **France did not conquer Vietnam in one piece.** Napoleon III took **Cochinchina** (Saigon & the Mekong Delta, ~4.8M by 1931) as a direct colony in 1858–67, plus a protectorate over **Cambodia** (1863). Under the **1874 Philastre Treaty**, France **evacuated Tonkin** and recognized the sovereignty of the **Nguyễn Empire of Đại Nam** (**Annam and Tonkin**, capital Huế, ~13.2M by 1931—roughly **75% of all Vietnamese**).
- Only in **1882–1884** (Rivière's Hanoi raid, Emperor Tự Đức's death in July 1883, Courbet's bombardment of Thuận An) did Jules Ferry's cabinet force the **Harmand/Patenôtre protectorates** on Huế, triggering the **Sino-French War (1884–85)**.
- **The razor's edge of 1885:**
  1. **28–30 March 1885:** Retreat from **Lạng Sơn**; **Clemenceau** destroys Ferry's ministry in the Chamber.
  2. **5 July 1885:** Regent Tôn Thất Thuyết and 14-year-old **Emperor Hàm Nghi (1871–1944)** break with the French garrison at Huế, flee to the mountains, and issue the ***Cần Vương*** ("Save the King") edict.
  3. **October 1885:** French legislative elections swing sharply against colonial adventures (Radicals + Monarchist Right both demand evacuation of Tonkin).
  4. **24 December 1885:** Prime Minister Henri Brisson asks the Chamber for 79 million francs in Tonkin credits. **In real history, the vote passed by ONLY FOUR VOTES: 274 to 270**—and *only* because Admiral Courbet's occupation of **Keelung and the Pescadores** had forced Qing China to sign the **Treaty of Tientsin (9 June 1885)** conceding Tonkin!

#### Testing Variant V1 (Recommended): The Flipped December 1885 Vote → Sovereign Đại Nam (Tonkin & Annam) + Rump French Cochinchina (Saigon & Cambodia)

- **Mechanism (Zero Pacifican gun-running, zero shots fired):**
  - Already in canon (`L804`, `L806`, `L879`): Immediately after Ferry's fall in spring 1885, **Soberanes's Pacifican squadron (with Kiyoshi)** and **Daniel Vance's Pacific Company** enter **Keelung** to protect the coal trade without battle, and Pacificans enter China's **Customs preventive service**.
  - **The butterfly:** With Courbet's Formosan blockade broken before a peace is sealed, Li Hongzhang refuses to surrender Chinese suzerainty or Tonkin cheaply at Tientsin; negotiations stall through the summer right as **Emperor Hàm Nghi's July 1885 rising** explodes across Annam and Tonkin and **cholera** ravages the French expeditionary corps.
  - On **24 December 1885**, without a signed Chinese treaty in hand and with Clemenceau hammering that Tonkin bleeds divisions needed on the Vosges, **the Chamber defeats Brisson's Tonkin credits** (flipping the historical 274–270 margin!).
  - **The 1886 Huế–Tientsin Withdrawal Settlement (`PROPOSED`):** Charles de Freycinet's cabinet executes an orderly diplomatic pullback—keeping France's older Second Empire colony of **Cochinchina (Saigon & the Mekong Delta)** and the **Cambodia protectorate**, securing commercial access at Haiphong and a frontier agreement with China, and **rescinding the 1883–84 Harmand/Patenôtre protectorates over Annam and Tonkin**.
  - **No French Laos:** Without Tonkin and Annam, France lacks the northeastern frontier to trigger the 1893 Paknam Crisis—leaving the Lao principalities on the Mekong's left bank under **Siam**.

- **Consequences for Vietnamese Monarchy & Nationalism by 1932:**
  - **A living sovereign:** **Emperor Hàm Nghi** (b. 1871, *hist.* d. 1944; aged 60–61 in 1932—exact generational peer of Julian Thorne and Kaʻiulani!) is never betrayed and exiled to Algeria in 1888. He returns from the mountains to **Huế** in 1886 as a genuine national monarch ruling **Đại Nam (Tonkin & Annam, ~13.2M people by 1931)**, holding Hanoi, Haiphong, Huế, the Red River Delta, and the **Hongay anthracite coal** basin.
  - **The Pacifica effect on Vietnamese nationalism:** Looking across 400 miles of the South China Sea at the **Philippine Crown (est. 1876)**—and north to **Meiji Japan**, **sovereign Korea (`CR-093`)**, and **reforming China (`CR-081`)**—Hàm Nghi's court realizes survival depends on fiscal and technical modernization, not neo-Confucian isolation.
    - **Phan Bội Châu (1867–1940)** and **Phan Châu Trinh (1872–1925)** do not become hunted exiles, bomb-makers, or *Đông Du* fugitives expelled from Japan. Instead, they become the rival wings of **Huế's constitutional-reform movement**—Châu the ardent monarchist-nationalist pressing for modern army/industry and eventual southern reunification, Trinh the civic constitutionalist pressing for examined civil service, Romanized *quốc ngữ* literacy, and parliamentary budget control (culminating in a **1908–12 Royal Charter** parallel to Korea's 1916 Charter and the Philippine Cortes).
    - **Material alignment with Pacifica:** Haiphong's deepwater works, the Hanoi–Vinh–Huế trunk railway, and Hongay's coal piers are financed on **San Francisco and Tokyo commercial credit** (on published royalties and 60 Hz Pacifican electrical standards, no foreign garrisons, no extraterritorial courts once Đại Nam's codes take effect). Vietnamese students train at Manila, Tokyo, and Carquinez rather than drifting into Parisian radicalism.
    - **What happens to Leninist communism?** **Nguyễn Ái Quốc (Ho Chi Minh, b. 1890 in Nghệ An—inside independent Annam!)** grows up as a subject of a sovereign modernizing kingdom rather than the French *Sûreté*. There is **no 1930 Yên Bái mutiny** and **no Indochinese Communist Party**.
    - **The unfinished 1932 fault line:** Vietnamese nationalism does not vanish—it becomes **constitutional southern irredentism**: the quiet, relentless demand to reunite the **4.8 million Vietnamese of French Cochinchina (Saigon & the Mekong Delta)** with Huế, pursued through press, commerce, and diplomacy rather than guerrilla war.
  - **Consequences for France & 1932 Canon:**
    - **Zero canon breakage:**
      - `L1786` (`APPROVED — CR-057`): Mariveles assembles trucks for **Saigon, Bangkok, and Batavia** → Saigon is *still* the capital of French Cochinchina!
      - `L1773` (`APPROVED — CR-082`): *"Of the sellers the Mekong comes last"* → the Mekong Delta is *still* French Cochinchina (with its rice surplus going to France, China, and Asia)!
      - `L1445`: *"Britain and France keep their Ottoman and African conquests"* → untouched!
      - `L1925` & `L1987` (`CR-086`): France keeps its gold and uncut war debt; **Đại Nam** sits outside the 1932 Thalassia Conference alongside Siam (`L2142`) because Paris refuses to sit beside a Huế plenipotentiary while Huế claims Saigon—leaving the `APPROVED` 1 August 1932 signing order in `L1987` completely untouched!
    - **Sharpens France's 1932 grievance:** Paris has an even deeper institutional memory of Pacifica: Victoria's 1885 Keelung squadron didn't just guard Chinese coal—it broke Ferry's Tonkin war, cost France two-thirds of Indochina, and left a Pacifica-aligned kingdom sitting right above Saigon.

#### Testing Variant V2 (Alternative — Full Unification Including Saigon by 1932): Honest Stress-Test
What if France had also lost **Cochinchina (Saigon & the Mekong Delta)** by 1932 so that *all* of Vietnam was unified under Hàm Nghi?
- **Why V2 is much harder to defend without breaking canon:**
  1. **1862–85:** France already held Saigon as a direct colony for 23 years before Keelung, with French settlers, courts, and naval yards—even Clemenceau's anti-Tonkin bloc in December 1885 demanded keeping Saigon, not abandoning Cochinchina.
  2. **1919 at The Hague:** France is already losing Alsace-Lorraine and receiving zero German reparations (`L1445`); stripping Cochinchina in 1919 would have made it impossible for Clemenceau to survive or sign `C-1919-HAGUE`.
  3. **1925–32 Debt-for-Saigon Trade:** `L1925` (`CR-086`) explicitly locks that France **sits on gold, asks for no credit, and receives NO cut in its Pacifican war debt in 1932**. Even cash-strapped, off-gold Britain in 1932 (`CR-084`) refuses to cede Malaya or Hong Kong, giving up only Labuan (7,000 people) and two copra atolls. A gold-rich France under Poincaré/Tardieu/Herriot would not sell Saigon for a debt reduction it didn't even get.
- **Verdict:** **Variant V1** achieves 100% of the author's thematic goal (France relieved of the heart of Vietnam in 1885–86; a Pacifica-aligned constitutional Nguyễn monarchy transforming Vietnamese nationalism with zero gun-running) while preserving **every single approved canon line** (`L1773`, `L1786`, `L1925`, `L1987`) and leaving a rich, historically plausible 1932 tension over Saigon. *(If the author still wants V2, we would need to design an explicit 1920s Saigon retrocession mechanism and amend `L1925` / `L1786`.)*

---

### B2. New Caledonia & French Oceania (1880–1932)

#### New Caledonia — Testing Option NC-A (Economic Orbit under the French Flag) vs. Option NC-B (Political Detachment)
- **Geography & Canon Lock (`L1953`, `APPROVED — CR-084`):**
  - The Concord's 10° S protocol runs from **Timor to 155° W** (stationing no warship and building no new base south of 10° S, excepting only *Tutuila, Swains, and Apia*).
  - **New Caledonia (~21° S, 165° E)** lies **inside** that zone, 750 miles east of Brisbane. Any Pacifican annexation or naval station there would shatter Australia's `CR-084` settlement and contradict `L1953`'s exact three-station annex. Therefore **Option NC-B (political transfer/annexation) fails the canon test.**
- **Option NC-A (Recommended — Economic, Industrial & Labor Orbit under French Sovereignty):**
  - **The Tonkin domino effect:** Historically (*Hist.*, A), Rothschild's **Société Le Nickel (SLN)** relied heavily on indentured **Tonkinese (northern Vietnamese)** contract miners to work New Caledonia's garnierite nickel mines. Under **Variant V1**, Tonkin is independent Đại Nam—**cutting off SLN's cheapest colonial labor pipeline**!
  - **The postwar capital & Depression squeeze (1919–1932):** With Paris starved of reparations in the 1920s and world nickel crashing in 1930–32 (forcing SLN and Ballande's *Calédonia* into the **1930 Calédonickel merger** and smelter shutdowns *Hist.*), New Caledonia needs three things only the Pacific order has: **(1) capital**, **(2) hydroelectric/electric-furnace smelting equipment** (Pacifica's 60 Hz standard at Yaté and Doniambo), and **(3) guaranteed nickel matte and chrome buyers** (Pacifica's alloy-steel/turbine champions and Japan's steelmakers, years before Sulawesi nickel opens under `CR-084`!).
  - **Result by 1932:** The French tricolor still flies over Nouméa, and no Concord warship stations there (respecting `L1953`). Yet **New Caledonia's economy sits firmly inside Pacifica's orbit**: Pacifican and Japanese syndicates hold minority equity and long-term matte/chrome offtake contracts with Calédonickel, Pacifican electrical equipment runs the Doniambo and Yaté furnaces, San Francisco/Sydney liners carry the ore, and Nouméa's settler *Conseil Général* presses Paris for customs autonomy from metropolitan France's 1928 tariff wall—and grumbles sharply in July 1932 when British Columbia adopts the name **Republic of Caledonia** (`L1909`).
  - **The quiet moral contrast (`CR-086` rule: shown, never named):** Unlike Fanning and Washington—where Ka Lōkahi's compact ends indenture in 1932 (`L1941`)—New Caledonia's mines operate under French colonial law, where the indigenous **Kanak** remain confined to reserves under the *Code de l'Indigénat* while Javanese and free-contract Pacific/Japanese crews work the smelters. Pacifica buys the nickel and never polices the colony.

#### French Oceania (*Établissements français de l'Océanie*: Tahiti, Marquesas, Tuamotus, Makatea)
- Lies **east of 155° W** (westernmost atoll Manuaʻe at ~154°42′ W), explicitly **outside** the Concord's 10° S protocol (`L1953`).
- Remains France's sole open Pacific naval anchorage (**Papeete**), modest in population (~40,000 in 1931), exporting **Makatea phosphate** (alongside Pacifica's Nauru) to Japan, Hawaiʻi, and Pacifica, and copra to San Francisco—a symbolic tricolor outpost watching the American-British-Pacifican Pacific close around it.

---

### B3. The Rest of the French Empire (Clean Strategic Altitude)
- **North Africa (Algeria, Tunisia, Morocco), French West & Equatorial Africa, and Levant Mandates (Syria & Lebanon):** France retains its entire African empire and its 1919 Ottoman conquests (`L1445`). These holdings are **the political fig leaf** that lets Clemenceau and the Third Republic survive the Hague peace without Alsace-Lorraine or German reparations—yet policing Syria (the 1925–27 Druze revolt) and Morocco (the 1925–26 Rif War) drains metropolitan military budgets already strained by northern reconstruction without German indemnities.
- **Shanghai French Concession (`L1831`):** Remains a French municipal administration whose courts pass to Chinese jurisdiction from February 1930 under the Nanjing settlement (`CR-081`).
- **Madagascar (~3.7M in 1931):** Elevated for one strategic reason (`L1705`). Between 1912 and 1927 over 100 tonnes of radioactive **betafite** and uranium-bearing crystals from the **Betafo** region were shipped to Paris for Marie Curie's radium work (*Hist.*). Immediately after Pacifica's autumn 1927 demonstration and the Hillebrand disclosure, Paris bars all foreign purchase and places Madagascar's uranium districts inside direct French colonial administration—making the island the material anchor of France's 1932 nuclear independence.

---

## C. Metropolitan France: The War, The Hague, Gold & the 1932 Nuclear Holdout (1914–1932)

### C1. The Great War & the Bitterest Peace (1914–1919)
- **War finance (`L1423`, `L1431`, `L1478`):** France fights on Pacifican gold-dollar advances (`C-1914-ENTENTE-LOANS`), sells or pledges its prewar Pacifican champion bonds back to San Francisco, borrows from Japan from 1917, pays the **Czechoslovak Legion** in francs drawn on Pacifican Entente credit, and sends **General Maurice Janin** (`CT-MAURICE-JANIN`) to Omsk.
- **The Treaty of The Hague (28 June 1919, `C-1919-HAGUE`):** Because the armistice of 11 November 1918 freezes the front while Germany still stands in northern France and Belgium (`L1441`), **Clemenceau** has to negotiate with Berlin through **Kaʻiulani** and **William Jennings Bryan** (`CR-043`) and swallow five bitter pills at once:
  1. **No German indemnity** (`L1445`): France must rebuild ten devastated northern *départements* out of its own borrowing and taxes.
  2. **No Alsace-Lorraine (`C-1919-ALSACE-LORRAINE`):** The Republic proclaimed at Strasbourg in November 1918 survives by plebiscite as a **neutral republic in customs and currency union with Switzerland**, guaranteed by the signatories. France loses not only a fifty-year symbol of *revanche*, but ~1.9 million people, Strasbourg's Rhine port, **Metz–Thionville iron ore** (~21 Mt/yr *Hist.*), and **Alsace potash**.
  3. **Bohemia stays in Vienna's federal monarchy (`C-1919-BOHEMIA`):** France must withdraw its 1918 recognition of the Czechoslovak National Council; **Edvard Beneš** (`CT-EDVARD-BENES`) refuses Masaryk's compromise and remains in Paris as the bitter conscience of France's lost eastern security system.
  4. **Naval inferiority (`C-1919-NAVAL-LIMITS`):** France and Italy are capped below Germany, and far below Britain and the combined Pacifica–Japan fleet.
  5. **Gold-dollar war debt intact (`L1454`):** France leaves The Hague owing San Francisco gold dollars with no German reparations stream to offset them.

### C2. Postwar Reconstruction, the Vosges Line, War Debt & the Gold Hoard (1919–1932)
- **Defense without the Rhine:** With neutral Alsace-Lorraine sitting across its old eastern target, France builds a shorter, deeper **Vosges–Meuse–Lorraine fortification belt** (the 1929–32 Maginot credits adapted to the 1871 frontier!) behind the neutral buffer, paired with an anxious Belgian frontier—forever haunted by a parliamentary-monarchist Germany that kept its Reich, its eastern clients, and Union bank lending (`L1445`, `L1454`).
- **From franc crisis to gold fortress (`1920–1932`):**
  - Rebuilding the devastated north without German reparations drives steeper deficits and inflation in 1920–26 than in our timeline, toppling the *Cartel des Gauches* (Herriot, 1924–26) in the July 1926 franc panic.
  - **Raymond Poincaré's *Union Nationale* (1926–29)** stabilizes the franc at roughly one-fifth of its prewar gold weight (de facto Dec 1926, legal **June 1928**), turning the **Bank of France's subterranean vault (*La Souterraine*)** into an intentional financial fortress: gold reserves surge from ~29 billion francs (1928) to **~75–80 billion francs (~$3.0 billion)** by mid-1932 (`MODEL`, calibrated to *Hist.* M: 82–83B francs with Alsace-Lorraine).
- **The San Francisco War-Debt Accord (`1926 / ratified 1929`, `PROPOSED`):**
  - Parallel to Britain's 1923 funding (`$1.2B` book, `~$49M/yr` over 62 years, `L1933`) and history's Mellon–Bérenger Agreement (signed April 1926, ratified July 1929), France funds its Pacifican gold-dollar war debt over 62 years in **1926** (ratified painfully under Poincaré in **July 1929**): funded book of **~$0.90 billion** (`MODEL`, ~$36M/yr annuity).
  - Suspended for 1931–32 under `C-1931-HOOVER-MORATORIUM`. At **Thalassia (1932)**, unlike Britain (which trades Caledonia, retrenchment, and Article I for 17 cancelled annuities), **France gets zero debt cut** (`L1925`)—leaving the **15 December 1932 resumption payment** as a live domestic crisis for Herriot's Chamber at the novel's end!
- **Third Republic Politics & the Revisionist Undercurrent (`L1957`):**
  - The Third Republic survives intact through 1932 (Clemenceau → Bloc National / Poincaré → Herriot 1924–26 → Poincaré 1926–29 → Tardieu/Laval 1929–32 → **Édouard Herriot** returns 3 June 1932).
  - **Aristide Briand** (d. March 1932) spends the 1920s trying to manage Germany through Locarno-style western guarantees and the Hague Court, while **Poincaré** and the nationalist right treat The Hague (1919) and the 1927 disclosure as an intolerable Pacifican tutelage.
  - **The 1932 shadow (`L1957`):** Beneš's circle in Paris, embittered officers, and nationalist journalists look outward toward the other two aggrieved outsiders—Russian resentment of 1919–21 losses and Union revanchists. Nothing formal is signed by August 1932, keeping the 1932 horizon unbroken while giving `L1957` concrete soil.

### C3. Standalone `MODEL` Table — France, Its Empire & Independent Đại Nam (1913–1932)

> *All figures below are `MODEL` estimates calibrated to Maddison/INSEE/Mouré historical baselines, adjusted for the permanent absence of Alsace-Lorraine (~1.9M pop., Metz-Thionville iron, Alsace potash) from 1919 and Tonkin/Annam (independent Đại Nam) from 1886.*

| Indicator | 1913 | 1920 | 1926 | 1932 | Basis / Canon anchor |
|---|---:|---:|---:|---:|---|
| **Metropolitan France population** | ~39.8 M | ~37.4 M | ~38.8 M | **~39.9 M** | *Hist.* 1931 census 41.8M minus ~1.9M Alsace-Lorraine (`C-1919-ALSACE-LORRAINE`) |
| **Metropolitan real GDP index** (1913 = 100) | 100 | ~80 | ~112 | **~106** | Slower 1920–25 recovery without reparations or Alsace-Lorraine; 1931–32 gold-bloc deflation |
| **Bank of France gold reserve** (US$/Pac. $ equiv.) | ~$0.68 B | ~$0.70 B | ~$0.71 B | **~$3.0 B** (~76–80B fr.) | *Hist.* M: 82–83B fr. in 1932; gold fortress enabling `L1925` refusal of credit |
| **Funded war debt to Pacifica** (gold-$ book) | — | ~$1.05 B (unfunded) | ~$0.95 B (funded) | **~$0.90 B** (~$36M/yr) | Proportional to Britain's `$1.2B` (`L1933`); paused 1931–32, **uncut in 1932** (`L1925`) |
| **Crude steel output** (Mt/yr) | ~4.7 Mt | ~2.3 Mt | ~5.8 Mt | **~4.2 Mt** | Lower than *Hist.* (8.4M in 1926 / 5.6M in 1932) without annexed Lorraine mills |
| **French Cochinchina + Cambodia pop.** | ~5.4 M | ~6.0 M | ~6.8 M | **~7.6 M** | Cochinchina ~4.8M + Cambodia ~2.8M; Mekong rice (~1.0–1.2 Mt/yr export) (`L1773`, `L1786`) |
| **Independent Đại Nam (Tonkin + Annam) pop.** *(contrast row — sovereign since 1886)* | ~10.8 M | ~11.6 M | ~12.4 M | **~13.2 M** | *Hist.* 1931 Tonkin ~8.1M + Annam ~5.1M; Hongay coal ~1.5–2.0 Mt/yr; Pacifica-aligned monarchy |
| **New Caledonia pop. / nickel matte** | ~51k / ~5.5 kt Ni | ~48k / ~3.2 kt Ni | ~52k / ~4.0 kt Ni | **~55k / ~5.0 kt Ni** | Calédonickel sustained through slump by Pacifican/Japanese contracts & 60 Hz smelting (`Part B2`) |
| **Madagascar pop. / uranium-bearing ore** | ~3.2 M / early radium | ~3.4 M / ~10 t/yr betafite | ~3.6 M / ~10–15 t/yr | **~3.7 M / state reserve** | *Hist.* 100+ t betafite 1912–27; foreign export barred autumn 1927 (`L1705`) |
| **African & Levant Empire pop.** (strategic altitude) | ~45 M | ~52 M | ~56 M | **~60 M** | Algeria/Tunisia/Morocco, AOF/AEF, Syria/Lebanon (`L1445`) |

---

### C4. The 1927 Wound & the 1932 Nuclear Holdout (Approved `F-5`)

- **Why 1927 breaks Paris's trust (`L1342`, `L1701`, `L1971`):**
  - In **1911**, **Marie Curie's** (`CT-MARIE-CURIE`) Paris school accepted the Nobel Prize in chemistry for "elements beyond uranium" produced by neutrons after Carquinez withdrew its work as unverified.
  - In **autumn 1927**, the Works' first record opening publishes **Hillebrand's 1911 withdrawal**, proving Carquinez knew the elements were fission products and **watched Paris be crowned for an error**.
  - Paris closes **Madagascar's uranium ores** to foreign buyers immediately (`L1705`) and builds its own quiet counter-effort around the **Institut du Radium** and the **Collège de France**.
- **France's Exact Nuclear Posture in August 1932 (`OPEN — CR-086` narrowed cleanly):**
  - **No separating plant** (`L1947`) and **NO pile yet in 1932** (`PROPOSED — CR-094`, leaving Europe's one small 1930–31 heavy-water pile to Germany for the future Central Europe CR—keeping `L1703` *"Germany comes later, starting from power reactors"* and `L1969` *"further from a weapon than Germany was"* 100% consistent).
  - **Four real cards on Paris's table in August 1932:**
    1. **Ore on French soil:** Madagascar's Betafo betafite/uranium districts under colonial state control since 1927 (`L1705`).
    2. **A world-class physics & radiochemistry school:** **Marie Curie** (64, still directing the Radium Institute), **Irène Joliot-Curie** and **Frédéric Joliot-Curie** (34 and 32—at the exact height of their 1931–32 neutron/beryllium-radiation work!), and **Paul Langevin** (60, Collège de France, advising Herriot's government quietly alongside younger theorists like Francis Perrin).
    3. **Unencumbered gold:** ~$3.0 billion in *La Souterraine*, requiring no San Francisco credit (`L1925`).
    4. **A corporate pipe to Norwegian heavy water:** **Banque de Paris et des Pays-Bas (Paribas)** historically held a major founding shareholding in **Norsk Hydro** (*Hist.*, W). By summer 1932—after Article I's third clause confirms to **Langevin** and **Joliot-Curie** that irradiated pile fuel contains something the Works will write a world treaty to seize (`L1971`)—French financial emissaries begin quiet technical inquiries in Oslo/Rjukan toward Norsk Hydro's electrolytic heavy water (`L1973`: *"nothing of what Norsk Hydro sells to others"*).
- **At Thalassia (June–August 1932, `L1925`, `L1971`, `L1973`, `L1987`):**
  - **Édouard Herriot** (Prime Minister from 3 June 1932) sends his plenipotentiary to sign the monetary settlement (on gold, asking no credit), the Final Act, and Article II, while **entering France's formal reservation on Article I**: Germany's renunciation binds Berlin regardless, France will not surrender irradiated fuel from its own future research to the Works that humiliated Paris in 1927, and France keeps its seat on the **Hague Arbitration Court bench** that hears Article I complaints and reads the fuel register.
  - **The price France pays:** No Realm nuclear pledge, and zero debt relief on its ~$0.90B war debt.
  - **Left strictly `OPEN` (post-1932 horizon):** Whether Paris succeeds in building a heavy-water pile after 1932, and how France's Article I reservation ultimately ends.

---

## D. Cast Plan, Commitments Ledger Plan & Decisions Needed

### D1. Tight Core Cast Plan (Registry 434 → 444 or 445)
Following the CR-093 discipline (register only sustained political, diplomatic, economic, or scientific anchors; leave minor/one-scene historical figures unregistered in prose):

- **Already registered (4):** `CT-FRENCH-MENTOR` (The Colonel at Taos), `CT-MARIE-CURIE` (Marie Curie), `CT-MAURICE-JANIN` (Gen. Maurice Janin), `CT-EDVARD-BENES` (Edvard Beneš in Paris).
- **Proposed new Metropolitan & Scientific IDs (8):**
  1. `CT-FERDINAND-DE-LESSEPS` — **Ferdinand de Lesseps** (1805–1894): architect of Suez and the failed French Panama Canal (1880–89); emblem of French universalist engineering bought out by Victoria's regency.
  2. `CT-JULES-FERRY` — **Jules Ferry** (1832–1893): Third Republic premier whose 1884–85 Tonkin war collides with Victoria's Keelung squadron and falls on 30 March 1885.
  3. `CT-GEORGES-CLEMENCEAU` — **Georges Clemenceau** (1841–1929): brings down Ferry over Tonkin (1885), meets Julian in Paris (1908–14), and as wartime Premier swallows the Hague peace (1919) through Kaʻiulani.
  4. `CT-RAYMOND-POINCARE` — **Raymond Poincaré** (1860–1934): wartime President, Premier who stabilizes the gold franc (1926–28) without reparations and builds the gold hoard that funds France's 1932 defiance.
  5. `CT-ARISTIDE-BRIAND` — **Aristide Briand** (1862–1932): meets Julian before 1914 (Agadir 1911), leads France's 1920s détente diplomacy until his death in March 1932.
  6. `CT-EDOUARD-HERRIOT` — **Édouard Herriot** (1872–1957): Radical premier (1924–26; returns 3 June 1932) who steers France's monetary entry and Article I reservation at Thalassia.
  7. `CT-IRENE-JOLIOT-CURIE` & `CT-FREDERIC-JOLIOT-CURIE` — **Irène** (1897–1956) and **Frédéric Joliot-Curie** (1900–1958): next generation of the Paris Radium Institute school reading Article I's third clause in 1932. *(Optional 9th: `CT-PAUL-LANGEVIN` — **Paul Langevin**, 1872–1946, senior scientific adviser to Herriot's cabinet linking Paris physics to the state.)*
- **Proposed new Vietnamese IDs (if Variant V1 approved, 2):**
  10. `CT-EMPEROR-HAM-NGHI` — **Emperor Hàm Nghi** (1871–1944): *Cần Vương* boy-emperor who returns to Huế after France's December 1885 Tonkin withdrawal and reigns over sovereign, Pacifica-aligned Đại Nam into 1932.
  11. `CT-PHAN-BOI-CHAU` — **Phan Bội Châu** (1867–1940): leading constitutional-nationalist statesman of Huế pressing modernization and peaceful southern reunification with Cochinchina. *(Phan Châu Trinh, Tromelin, Perrin, Courbet, Brisson, Freycinet, Francis Perrin, Albert Sarraut remain unregistered prose background.)*

### D2. Commitments Ledger Plan (only what enters `master_storyline.md`)
- **Existing `FR` entries updated with `CR-094` context (no breakage):** `C-1848-UK-DECLARATION`, `C-1914-ENTENTE-LOANS`, `C-1919-HAGUE`, `C-1919-ALSACE-LORRAINE`, `C-1931-HOOVER-MORATORIUM`, `C-1932-THALASSIA`, `C-1932-FINAL-ACT`, `C-1932-ARTICLE-II`.
- **Proposed new entries (2–3):**
  1. `C-1886-HUE-WITHDRAWAL` *(if Variant V1 approved)*: **1886 Franco-Chinese-Vietnamese Settlement** — France rescinds the 1883–84 Annam/Tonkin protectorates after the December 1885 Chamber defeat, retaining Cochinchina and Cambodia; Đại Nam (Tonkin & Annam) stands sovereign under Emperor Hàm Nghi. *(Parties: `FR`, `CN`, `VN` / Đại Nam.)*
  2. `C-1926-FR-DEBT-FUNDING`: **San Francisco–Paris War-Debt Funding Accord** (signed 1926, ratified July 1929) — funds France's Pacifican Entente loans (~$0.90B gold dollars over 62 years), paused by 1931 moratorium and left uncut in 1932. *(Parties: `PAC`, `FR`.)*
  3. *(Optional, if given a formal treaty line in `master_storyline.md`)* `C-1928-CALEDONICKEL-OFFTAKE` or keep New Caledonia's private corporate/smelting contracts **outside** the state-commitments ledger (matching `CR-086`'s rule that private commercial contracts are not state treaties!). *Recommendation: keep New Caledonia's SLN/Calédonickel contracts out of `ledger.toml` as private commercial deals.*

---

### D3. Decisions Needed From the Author Before Drafting Formal `CR-094.md`

| ID | Question | Recommendation |
|---|---|---|
| **D-1** | Approve the connected 4-act 19th-century progression (1849 Honolulu → 1867 Mexico / 1871 Japan → 1885 Keelung/Tonkin → 1889 Panama / 1897 Labels / 1905 Russian bonds / 1911 Nobel)? | **Approve** — ties every existing canon touchpoint into one causal ladder. |
| **D-2** | **Vietnam counterfactual:** Approve **Variant V1** (Keelung removes Courbet's lever → Dec 1885 Chamber defeats Tonkin credits → independent, Pacifica-aligned **Đại Nam** under **Emperor Hàm Nghi** [Tonkin + Annam, ~13.2M] while France clings to **Cochinchina [Saigon] + Cambodia [~7.6M]**; Siam keeps Laos; zero gun-running, zero canon breaks), OR push for **Variant V2** (full unification including Saigon by 1932, requiring a 1920s Saigon exit & amending `L1925`)? | **Variant V1** — historically razor-sharp (4-vote historical flip), zero canon contradictions, rich unfinished 1932 tension over Saigon. |
| **D-3** | **New Caledonia:** Approve **Option NC-A** (stays under the French flag—preserving Australia's 10° S line in `L1953`—while falling squarely into **Pacifica's economic, electrical, and nickel-offtake orbit**, accelerated by the loss of Tonkinese labor under V1)? | **Option NC-A** — fits `CR-084` (`L1953`) and Pacifica's "money and contracts, no flag" doctrine cleanly. |
| **D-4** | Approve the metropolitan postwar structure (Vosges–Meuse fortification behind neutral Alsace-Lorraine, no Metz-Thionville iron/Alsace potash, 1926/1929 San Francisco debt funding of ~$0.90B left uncut in 1932, Poincaré gold fortress of ~$3.0B, standalone `MODEL` table)? | **Approve.** |
| **D-5** | Confirm the 1932 nuclear posture: **no French pile yet in 1932** (Europe's 1930–31 pile left to Germany), Madagascar betafite held since 1927, Radium Institute school (Curie, Joliot-Curies, Langevin), and **Paribas → Norsk Hydro** heavy-water inquiries just beginning in 1932, with the end of France's reservation kept post-1932 `OPEN`? | **Approve** (follows your `F-5` approval). |
| **D-6** | Confirm the tight cast list (**10–11 new IDs**: Lesseps, Ferry, Clemenceau, Poincaré, Briand, Herriot, Irène & Frédéric Joliot-Curie, + optional Paul Langevin, + Hàm Nghi & Phan Bội Châu if V1 approved)? | **Approve** (recommend including **Paul Langevin** as Herriot's senior scientific bridge—11 new IDs total, registry `434 → 445`). |
| **D-7** | Confirm ledger plan: add `C-1886-HUE-WITHDRAWAL` (if V1) and `C-1926-FR-DEBT-FUNDING`; keep New Caledonia's private SLN/Calédonickel contracts out of `ledger.toml`? | **Approve.** |
