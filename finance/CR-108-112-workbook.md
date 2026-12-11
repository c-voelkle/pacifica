# CR-108 to CR-112: the founding years 1848–52 in the workbook (9 December 2026)

Built by `finance/build/cr108_112_founding.py` on the CR-083–086 workbook. Master lever `fy_on`: at 0 the build reproduces the input workbook exactly (checked after LibreOffice recalculation: 117,117 values outside Levers, Events and Changes, none differs). All amounts MODEL.

**Authorization:** the author, 9 December 2026, 19:47 ("W1-w4 make sense to me and are approved. Please make the suggested changes and then hold before Integration"), on section 10 of `book-agent/revision/CR-108-112-integration-plan.md`. The CRs were integrated on 11 December 2026 on `integration/cr-108-112`. The rows follow drafts whose decisions are all approved, and their Story status reads Approved for that reason. The column is not a canon label.

## What is added (Events rows)

| Row | Years | Category | Story (Stress) $m | What |
| --- | --- | --- | --- | --- |
| E266 | 1849 | War & operations, in gold | 0.08 (0.12) | Castro's soldiers' arrears, paid in coin at Monterey in the spring from the winter's royalties (`CR-109` `D-21`; `fy_arrears`) |
| E267 | 1850–52 | Subsidy & guarantee | 0.10 a year (0.15) | The war-damages act of 1849 for the losses of 1846, in three instalments (`CR-109` `D-10`; `fy_damages` total 0.30). Scale: the U.S. board on the California Battalion's claims had $865,803 presented and about $130,000 allowed when it reported |
| E268 | 1852–56 | Subsidy & guarantee | 0.05 a year (0.07) | The Republic's grant to the San Francisco police and daily criminal court (`CR-109` `D-13`; `fy_police`) |
| E269 | 1852 | Subsidy & guarantee | 0.05 (0.07) | The Republic's half of the stone jail (`fy_jail`) |
| E270 | 1852 | Purchase | 0.40 (0.60) | The Land Fund buys out the confirmed Sacramento holders, Sutter's remaining lots included (`CR-109` `D-11`; `fy_sac`) |
| E271 | 1853–57 | Receipt | 0.09 a year (0.12) | The occupants' instalments on their improved plots (`fy_sac` × `fy_sac_ret` 1.125, Stress 1.0, over five years) |
| E272 | 1848 | Debt assumed | 0.883 | The London coupons of 1 July 1848 and 1 January 1849 capitalized into principal (`CR-108` `D-7`, `B3`): E01 × the 1848 coupon |
| E273 | 1849 | Receipt | 0.471 | Cash correction: in 1849 only the July coupon on the London debt is paid in cash, half a year on E01 + E272 |

**Not added (plan `W-1`, `W-2`, `W-4`).**
- The counties' half of the licences (`CR-109` `D-4`) is earmarked inside the Budget's civil-services and public-works lines ($1.7m and $1.2m in 1850), not added to them.
- The revenue guard of 1852 (`CR-109` `D-39`) comes from the army path, which grows from 2,200 to 3,000 men in 1852.
- `CR-110`, `CR-111` and `CR-112` move no Treasury money:
  - the Soscol act conveys land without cash, and the workbook buys no Mare Island;
  - Frémont's escrow is private rent;
  - June 1856 falls inside the army path;
  - the Carquinez royalty share falls inside Technical programmes.

## Results

| | Before | **After** |
| --- | --- | --- |
| Budget balance 1849 / 1850 / 1851 / 1852, Story ($m) | 0.33 / 0.27 / 1.42 / 1.18 | **0.67 / 0.13 / 1.28 / 0.53** |
| The same, Stress | 0.33 / 0.26 / 1.41 / 1.03 | 0.62 / 0.07 / 1.21 / 0.08 |
| New bonds 1849 / 1850 / 1851 / 1852, Story ($m) | 1.40 / 0.34 / 0 / 0.04 | 1.20 / 0.38 / 0 / 0.76 |
| Public debt, end 1852 / 1859, Story ($m) | 16.08 / 1.12 | 17.57 / 2.95 |
| London clear (total debt no more than the Republic's own bonds issued to date) | 1858 | **1859** (§8) |
| Story / Stress failed checks | 0 / 51 | **0 / 51** |
| Public debt 1887 / 1932, Story ($m) | 106.86 / 1,927.63 | unchanged |
| Residents, GDP | | unchanged |

The budget stays in surplus after the coupon in every year from 1849 to 1852, in both cases. That is what `CR-109` requires of the arrears, the war damages and the police. The new bonds of 1852 fit `CR-109` A1.5: the works of 1852 are financed on the Republic's credit. GDP does not move, so the energy pair was not re-iterated.

The check that led here (plan §10) also ran every row as extra money, the counties' half included. In that run the budget is in deficit in 1850 and 1852, and London stays open until about 1863.

Financial workbook SHA-256 `1c6feae54760896d076183a449898698706a39b010da80ca849eed157d1c6f96`.
