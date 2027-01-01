"""Reproducible Wembley desktop estimates: no quotations or client instructions."""
from decimal import Decimal as D, ROUND_HALF_UP
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUTS = ROOT / "projects/wembley-cost-inputs.csv"
def money(x):
    return x.quantize(D(".01"), rounding=ROUND_HALF_UP)
def nonnegative(value):
    v = D(str(value))
    if not v.is_finite() or v < 0:
        raise ValueError("Expected finite nonnegative amount")
    return v

def estimate(case, option, factor="1", risk_rate=".15", path=INPUTS):
    multiplier, risk = nonnegative(factor), nonnegative(risk_rate)
    if multiplier == 0 or risk > 1:
        raise ValueError("Invalid scenario multiplier or risk")
    works = fees = D(0)
    seen = set()
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if (row["case"], row["option"]) != (case, option):
                continue
            if row["id"] in seen:
                raise ValueError("Duplicate line item")
            seen.add(row["id"])
            amount = money(nonnegative(row["quantity"])*nonnegative(row["rate_gbp"])*multiplier)
            if row["class"] == "works":
                works += amount
            elif row["class"] == "fees":
                fees += amount
            else:
                raise ValueError("Unknown cost class")
    if not seen:
        raise ValueError("Unknown case/option")
    prelim = money(works*D(".12"))
    ohp = money((works+prelim)*D(".10"))
    contract = works+prelim+ohp
    reserve = money((contract+fees)*risk)
    return dict(works=works,prelim=prelim,ohp=ohp,contract=contract,
                fees=fees,reserve=reserve,ex_vat=contract+fees+reserve)

def bridgewater_delta(nia_per_home="70", efficiency=".78", res_rate="2300", industrial_rate="1450"):
    """Planning comparison: hypothetical marginal area only; not scheme cost."""
    a,e,r,i = map(nonnegative,(nia_per_home,efficiency,res_rate,industrial_rate))
    if not a or not e or e > 1:
        raise ValueError("Invalid floor area or efficiency")
    homes, industrial = D(173-124),D(2228-1878)
    residential_gia = homes*a/e
    return dict(homes_delta=homes,industrial_gia_delta=industrial,
                assumed_res_gia_delta=residential_gia,
                res_direct=money(residential_gia*r),industrial_direct=money(industrial*i),
                total_direct=money(residential_gia*r)+money(industrial*i))

def barham_budget(uplift="0"):
    """Published baseline; stress adds VAT on additional works only; fees unchanged."""
    p=nonnegative(uplift)
    works,fees,vat,published,reserves = map(D,("266834","26683","58704","352221","369978"))
    change=money(works*p)
    extra_vat=money(change*D(".20"))
    stressed=published+change+extra_vat
    return dict(published=published,works=works,fees=fees,vat=vat,
                arithmetic_check=works+fees+vat,vat_rounding_difference=vat-money((works+fees)*D(".20")),
                extra_works=change,extra_vat=extra_vat,stressed_budget=stressed,
                remaining_restricted_funds=reserves-stressed)
