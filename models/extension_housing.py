"""C05 extension and C12 housing case arithmetic. All extension rates assumed."""
import csv
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
from models.boq import extend

ROOT = Path(__file__).resolve().parents[1]
EXTENSION = ROOT / "projects" / "C05-rear-extension" / "measurement-rates.csv"

def money(v):
    return v.quantize(D(".01"), rounding=ROUND_HALF_UP)

def extension_geometry(depth="4"):
    d, width, rise, eave, wall = D(str(depth)), D("5"), D("1.2"), D("2.4"), D(".30")
    if not d.is_finite() or d <= wall:
        raise ValueError("Invalid depth")
    # Approximate three-sided strip centreline, corner treatment explicit.
    trench = width-wall+2*(d-wall/2)
    roof = width*(d*d+rise*rise).sqrt()
    wall_gross = width*eave+2*d*(eave+rise/2)
    wall_net = wall_gross-D("3")*D("2.1")-2*D("1")*D(".9")
    if wall_net <= 0 or roof <= 2*D(".78")*D("1.18"):
        raise ValueError("Openings incompatible with geometry")
    return {
        "fixed":D(1),"two":D(2),"eaves":width,
        "gross_floor":width*d,"internal_floor":(width-2*wall)*(d-wall),
        "trench_length":trench,"trench_excavation":trench*D(".6"),
        "foundation_concrete":trench*D(".6")*D(".3"),
        "below_ground_wall":trench*D(".45"),
        "wall_gross":wall_gross,"net_wall":wall_net,"roof_gross":roof,
        "lining":wall_net+roof-2*D(".78")*D("1.18")
    }

def extension_budget(depth="4", rate_change="0", risk_rate=".15", path=EXTENSION):
    geometry = extension_geometry(depth)
    change, risk = D(str(rate_change)), D(str(risk_rate))
    if not all(x.is_finite() for x in (change,risk)) or change <= -1 or risk < 0:
        raise ValueError("Invalid scenario")
    with open(path, newline="", encoding="utf-8") as f:
        rows = [dict(r, quantity=geometry[r["measure"]], rate=D(r["rate"])*(1+change))
                for r in csv.DictReader(f)]
    items = extend(rows)
    direct = sum((r["amount"] for r in items), D(0))
    prelim = money(direct*D(".12"))
    ohp = money((direct+prelim)*D(".10"))
    contract = direct+prelim+ohp
    reserve = money(contract*risk)
    fees = money(contract*D(".10"))
    ex = contract+reserve+fees
    vat = money(ex*D(".20"))
    return dict(items=items,direct=direct,preliminaries=prelim,overhead_profit=ohp,
                contract=contract,reserve=reserve,fees=fees,ex_vat=ex,vat=vat,inc_vat=ex+vat)

def housing_metrics():
    original, remaining, pretender = D("13200000"),D("1800000"),D("2200000")
    award, scheme, bond = D("2675658"),D("17010146"),D("1300000")
    units=D(40)
    return dict(original=original,remaining_estimate=remaining,pretender_estimate=pretender,
                completion_award=award,revised_scheme=scheme,bond_cap=bond,units=units,
                comparison_remaining=award-remaining,comparison_pretender=award-pretender,
                pretender_change_pct=(award-pretender)/pretender*100,
                original_per_home=original/units,completion_per_home=award/units,scheme_per_home=scheme/units)

def housing_stress(extra_fraction="0", bond_recovery="0"):
    values=housing_metrics()
    extra, recovery=D(str(extra_fraction)), D(str(bond_recovery))
    if not all(x.is_finite() for x in (extra,recovery)) or extra<0 or recovery<0 or recovery>values["bond_cap"]:
        raise ValueError("Invalid scenario")
    additional=money(values["completion_award"]*extra)
    revised_gross=values["revised_scheme"]+additional
    return dict(additional=additional,gross=revised_gross,assumed_recovery=recovery,
                net=revised_gross-recovery)

if __name__=="__main__":
    for d in ("4","3"):
        x=extension_budget(d)
        print("Extension",d,{k:money(v) for k,v in extension_geometry(d).items()})
        print({k:v for k,v in x.items() if k!="items"})
    for rate,risk in (("-.10",".10"),(".10",".25")):
        print("Sensitivity",rate,risk,extension_budget(rate_change=rate,risk_rate=risk)["inc_vat"])
    print("Housing", {k:money(v) for k,v in housing_metrics().items()})
    for extra,rec in (("0","0"),("0","1300000"),(".05","650000"),(".10","0")):
        print("Housing stress",extra,rec,housing_stress(extra,rec))
