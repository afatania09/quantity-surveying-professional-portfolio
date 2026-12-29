"""C04 dwelling and C10 industrial estimates; quantities and rates are scenario assumptions."""
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[1]
PATHS = {
    "damp": ROOT / "projects/C04-mustow-street/estimate-inputs.csv",
    "industrial": ROOT / "projects/C10-middleforth/estimate-inputs.csv",
}
SCENARIOS = {"damp": ("investigate", "targeted", "extended"),
             "industrial": ("repair", "renew", "adverse")}
def money(x):
    return x.quantize(D(".01"), rounding=ROUND_HALF_UP)

def number(x):
    v = D(str(x))
    if not v.is_finite() or v < 0:
        raise ValueError("Expected finite non-negative number")
    return v

def estimate(case, scenario, rate_factor="1", risk_rate=None, path=None):
    if case not in SCENARIOS or scenario not in SCENARIOS[case]:
        raise ValueError("Unknown case or scenario")
    factor = number(rate_factor)
    risk = number(risk_rate if risk_rate is not None else
                  (".20" if case == "damp" else ".15"))
    if factor == 0 or risk > 1:
        raise ValueError("Invalid rate factor or risk")
    items = []
    seen = set()
    with open(path or PATHS[case], newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["id"] in seen:
                raise ValueError("Duplicate item ID")
            seen.add(row["id"])
            if scenario not in row["scenarios"].split("|"):
                continue
            quantity, rate = number(row["quantity"]), number(row["rate_gbp"])
            amount = money(quantity * rate * factor)
            items.append(dict(row, amount=amount))
    if not items:
        raise ValueError("Empty scope")
    direct = sum((r["amount"] for r in items), D(0))
    # Client-procured surveys are outside the works contract and its markups.
    survey_ids = {"D01", "D02", "D03", "D10", "W01", "W02"}
    fees = sum((r["amount"] for r in items if r["id"] in survey_ids), D(0))
    works = direct - fees
    prelim = money(works * (D(".10") if case == "damp" else D(".12")))
    ohp = money((works + prelim) * D(".10"))
    contract = works + prelim + ohp
    reserve = money((contract + fees) * risk)
    ex_vat = contract + fees + reserve
    vat = money(ex_vat * D(".20"))  # assumed standard-rate gross cash budget only
    return dict(items=items, direct=direct, works_direct=works, professional_fees=fees,
                preliminaries=prelim, overhead_profit=ohp,
                contract=contract, reserve=reserve, ex_vat=ex_vat, vat=vat,
                inc_vat=ex_vat + vat)

def auction_cash(works, purchase="195000"):
    """Historical advertised fee terms, not actual paid fees; no SDLT or finance."""
    p, w = number(purchase), number(works)
    buyer_premium = D("1140")
    admin = max(D("1200"), money(p * D(".003")))
    return dict(purchase=p, premium=buyer_premium, admin=admin, works=w,
                subtotal=p+buyer_premium+admin+w)

def roof_area(length="30", width="20", rise="1.75"):
    """Two symmetric pitches, excludes overhangs, no deduction for penetrations."""
    l, w, r = map(number, (length, width, rise))
    if l == 0 or w == 0:
        raise ValueError("Invalid footprint")
    return 2*l*((w/2)**2+r**2).sqrt()

if __name__ == "__main__":
    for case, scenarios in SCENARIOS.items():
        for scenario in scenarios:
            b = estimate(case, scenario)
            print(case, scenario, {k: v for k, v in b.items() if k != "items"})
