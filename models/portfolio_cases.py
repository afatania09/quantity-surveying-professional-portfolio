"""Reproduce the bathroom and QR3 case-study figures; no live quotations."""
import csv
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_CEILING
from pathlib import Path
from models.boq import extend

ROOT = Path(__file__).resolve().parents[1]
BATH = ROOT / "projects" / "C02-bathroom" / "resource-estimate.csv"

def money(x):
    return x.quantize(D("0.01"), rounding=ROUND_HALF_UP)

def bathroom_quantities():
    length, width, height = D("2.4"), D("2.0"), D("2.4")
    door, window = D(".8")*D("2"), D(".6")*D(".8")
    wall = 2*(length+width)*height-door-window
    packs = (wall*D("1.10")).to_integral_value(rounding=ROUND_CEILING)
    return {"floor_m2":length*width, "wall_m2":wall, "wall_tile_packs":packs}

def bathroom_cost(path=BATH, labour_change="0", risk_rate=".15"):
    with open(path, newline="", encoding="utf-8") as f:
        rows = extend(csv.DictReader(f))
    by_category = {}
    for row in rows:
        key=row["category"]
        by_category[key]=by_category.get(key,D(0))+row["amount"]
    if (D(labour_change)<=-1 or D(risk_rate)<0):
        raise ValueError("Invalid scenario")
    direct=sum(by_category.values(),D(0))+by_category["Labour"]*D(labour_change)
    prelim=D("200")
    overhead=(direct+prelim)*D(".12")
    contract=direct+prelim+overhead
    contingency=contract*D(risk_rate)
    excluding=contract+contingency
    # Simplified domestic scenario, not a VAT determination.
    vat=excluding*D(".2")
    return dict(direct=direct,preliminaries=prelim,overhead_profit=overhead,
                contract=contract,risk=contingency,excluding_vat=excluding,
                vat=vat,including_vat=excluding+vat)

def qr3_metrics():
    budget, award, savings = D(800000), D(1426930), D(540000)
    return dict(initial_budget=budget,award_ex_vat=award,
                award_inc_vat=award*D("1.2"),increase=award-budget,
                increase_pct=(award-budget)/budget*100,
                annual_gross_savings=savings,gross_savings_ratio_years=award/savings)

if __name__=="__main__":
    print("Bathroom dimensions:", bathroom_quantities())
    for name, labour, risk in [("low","-.15",".10"),("base","0",".15"),("high",".15",".25")]:
        print(name,{k:str(money(v)) for k,v in bathroom_cost(labour_change=labour,risk_rate=risk).items()})
    print("QR3:",{k:str(money(v)) for k,v in qr3_metrics().items()})
