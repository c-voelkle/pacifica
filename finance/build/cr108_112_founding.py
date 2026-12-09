"""CR-108 to CR-112: the founding years 1848-52 in the workbook (9 December 2026).

    python3 finance/build/cr108_112_founding.py IN.xlsx OUT.xlsx [--off]

IN is the current workbook (after cr083_086_endgame.py). The script never recalculates; run
LibreOffice afterwards. With --off the master lever fy_on is saved at 0 in both cases, which must
reproduce IN's values exactly (every row's amount is multiplied by fy_on).

Authorization: the author, 9 December 2026, 19:47 ("W1-w4 make sense to me and are approved. Please
make the suggested changes and then hold before Integration"), on section 10 of
book-agent/revision/CR-108-112-integration-plan.md. Amounts MODEL.

What this adds, as Events rows:
- Castro's soldiers' arrears, paid in coin at Monterey in the spring of 1849 (CR-109 D-21);
- the war-damages act of 1849, paid in three instalments 1850-52 (CR-109 D-10);
- the Republic's grant to the San Francisco police, 1852-56, and its half of the stone jail (CR-109 D-13);
- the Land Fund's buy-out of the confirmed Sacramento holders in 1852, Sutter's remaining lots
  included, and the occupants' instalments of 1853-57 (CR-109 D-11);
- the London coupons of 1 July 1848 and 1 January 1849 capitalized into principal (CR-108 D-7, B3),
  and the cash correction for 1849, when only the July coupon is paid in cash.

What is not added, and why (plan W-1, W-2, W-4):
- the counties' half of the licences (CR-109 D-4) is earmarked inside the Budget's civil-services
  and public-works lines, not added to them (W-1);
- the revenue guard of 1852 (CR-109 D-39) is drawn from the army path, 2,200 to 3,000 men in 1852 (W-2);
- CR-110, CR-111 and CR-112 move no Treasury money: the Soscol act conveys land without cash,
  Fremont's escrow is private rent, June 1856 is inside the army path (W-4).
"""
from __future__ import annotations

import argparse
import copy
import sys
from pathlib import Path

import openpyxl

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cr041_russian_war as base  # noqa: E402

AUTHOR = "the author, 9 December 2026, 19:47"
base.AUTHOR = AUTHOR

LEVERS = [
    "— CR-108 to CR-112: the founding years 1848-52 (9 Dec 2026) —",
    ("fy_on", "Founding years: 1 = on; 0 = the input workbook exactly", 1, 1, "switch",
     "Author, 9 Dec 2026, 19:47", "0 reproduces the input workbook exactly. 1 adds the Events rows of CR-108 and CR-109."),
    ("fy_arrears", "Founding years: Castro's soldiers' arrears, paid spring 1849 ($m)", 0.08, 0.12, "$m",
     "CR-109 D-21 (MODEL)", "About 200 men for eighteen months at Mexican presidial pay, with the officers. "
     "Paid from the royalties of the winter of 1848-49. Stress: half as much again."),
    ("fy_damages", "Founding years: war-damages act of 1849, total awards ($m)", 0.3, 0.45, "$m",
     "CR-109 D-10 (MODEL)", "Losses of 1846 valued by the circuit court's appraisers; Vallejo's Sonoma the largest claim. "
     "Scale: the U.S. board on the California Battalion's claims had $865,803 presented and about $130,000 allowed "
     "when it reported. Paid in three instalments, 1850-52."),
    ("fy_police", "Founding years: grant to the San Francisco police, a year 1852-56 ($m)", 0.05, 0.07, "$m",
     "CR-109 D-13 (MODEL)", "The Republic's share of a paid police and a daily criminal court; the city levies the rest."),
    ("fy_jail", "Founding years: the Republic's half of the stone jail, 1852 ($m)", 0.05, 0.07, "$m",
     "CR-109 D-13 (MODEL)", "One payment."),
    ("fy_sac", "Founding years: Land Fund buy-out of confirmed Sacramento holders, 1852 ($m)", 0.4, 0.6, "$m",
     "CR-109 D-11 (MODEL)", "Confirmed holders paid at the register's valuation, Sutter's remaining lots included "
     "(Hock Farm kept). Stress: half as much again."),
    ("fy_sac_ret", "Founding years: Sacramento instalments received / buy-out", 1.125, 1.0, "×",
     "CR-109 D-11 (MODEL)", "Occupants pay over five years, 1853-57, with interest. Stress: principal only."),
]

# (id, start, end, label, category, formula for H, section, paid in gold)
ROWS = [
    ("E266", 1849, 1849, "Castro's soldiers' arrears, paid at Monterey from the winter's royalties (CR-109)",
     "War & operations", "=fy_on*fy_arrears", "§5", "Yes"),
    ("E267", 1850, 1852, "War-damages act of 1849: instalments on the losses of 1846 (CR-109)",
     "Subsidy & guarantee", "=fy_on*fy_damages/3", "§5", "No"),
    ("E268", 1852, 1856, "Grant to the San Francisco police and daily criminal court (CR-109)",
     "Subsidy & guarantee", "=fy_on*fy_police", "§6", "No"),
    ("E269", 1852, 1852, "The Republic's half of the San Francisco stone jail (CR-109)",
     "Subsidy & guarantee", "=fy_on*fy_jail", "§6", "No"),
    ("E270", 1852, 1852, "Land Fund buys out the confirmed Sacramento holders, Sutter's lots included (CR-109)",
     "Purchase", "=fy_on*fy_sac", "§6", "No"),
    ("E271", 1853, 1857, "Sacramento occupants' instalments on their improved plots (CR-109)",
     "Receipt", "=fy_on*fy_sac*fy_sac_ret/5", "§6", "No"),
    ("E272", 1848, 1848, "London coupons of 1 July 1848 and 1 January 1849 capitalized into principal (CR-108)",
     "Debt assumed", "=fy_on*{E01}*Paths!$Y$8", "§4", "No"),
    ("E273", 1849, 1849, "1849: only the July coupon on the London debt is paid in cash (CR-108)",
     "Receipt", "=fy_on*({E01}+{E272})*Paths!$Y$9/2", "§5", "No"),
]


def add_rows(wb) -> None:
    E = wb["Events"]
    used = [r for r in range(6, 401) if E.cell(r, 1).value or E.cell(r, 2).value]
    ids = {E.cell(x, 1).value: x for x in used}
    if "E01" not in ids:
        raise SystemExit("Events has no E01 (the London debt)")
    refs = {"E01": f"Events!$H${ids['E01']}"}
    r = max(used) + 1
    for rid, a, b, label, cat, h, sec, gold in ROWS:
        if rid in ids:
            raise SystemExit(f"Events already has {rid}")
        refs[rid] = f"Events!$H${r}"
        for c in range(1, 14):
            E.cell(r, c)._style = copy.copy(E.cell(r - 1, c)._style)
        E.cell(r, 1).value = rid
        E.cell(r, 2).value = a
        E.cell(r, 3).value = b
        E.cell(r, 4).value = label
        E.cell(r, 5).value = cat
        E.cell(r, 8).value = h.format(**refs)
        E.cell(r, 9).value = f'=IF(H{r}="","",H{r}*(C{r}-B{r}+1))'
        E.cell(r, 10).value = gold
        E.cell(r, 11).value = "Approved"
        E.cell(r, 12).value = sec
        E.cell(r, 13).value = "MODEL; see finance/CR-108-112-workbook.md"
        r += 1
        if r > 400:
            raise SystemExit("Events table full")


def log(wb, off: bool) -> None:
    Ch = wb["Changes"]
    n = Ch.max_row + 1
    Ch.cell(n, 1).value = "9 Dec: CR-108 to CR-112"
    Ch.cell(n, 2).value = "The founding years 1848-52"
    Ch.cell(n, 3).value = (
        "Master lever fy_on (at 0 the input workbook exactly). Events E266-E273: Castro's arrears (1849); the war-damages "
        "act (1850-52); the San Francisco police grant (1852-56) and jail; the Sacramento buy-out (1852) and instalments "
        "(1853-57); the London coupons of 1848-49 capitalized and 1849's cash correction. The counties' half of the licences "
        "is earmarked inside civil services and works, and the revenue guard comes from the army path (plan W-1, W-2). MODEL.")
    for c_ in range(1, 4):
        Ch.cell(n, c_)._style = copy.copy(Ch.cell(n - 1, c_)._style)
    if off:
        L = wb["Levers"]
        rr = int(wb.defined_names["fy_on"].attr_text.split("$")[-1])
        L.cell(rr, 3).value = 0
        L.cell(rr, 4).value = 0


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--off", action="store_true")
    a = ap.parse_args()
    wb = openpyxl.load_workbook(a.src)
    if "eg_on" not in wb.defined_names:
        raise SystemExit("needs the workbook after cr083_086_endgame.py")
    if "fy_on" in wb.defined_names:
        raise SystemExit("the founding years already added")
    base.add_levers(wb, LEVERS)
    add_rows(wb)
    log(wb, a.off)
    wb.save(a.dst)
    print(f"wrote {a.dst}: {len(LEVERS) - 1} levers, Events E266-E273")


if __name__ == "__main__":
    main()
