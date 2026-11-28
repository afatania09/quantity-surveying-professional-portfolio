"""Illustrative estimate engine; rates and quantities must be independently verified."""
import csv
from decimal import Decimal as D
def estimate(rows, preliminaries=D("0.12"), risk=D("0.20"), fees=D("0.10"), vat=D("0.20")):
    direct = sum((D(r["quantity"])*D(r["rate"]) for r in rows), D(0))
    prelim = direct*preliminaries
    contingency = (direct+prelim)*risk
    professional = (direct+prelim)*fees
    subtotal = direct+prelim+contingency+professional
    return dict(direct=direct, preliminaries=prelim, risk=contingency, fees=professional, subtotal=subtotal, illustrative_vat=subtotal*vat, total=subtotal*(1+vat))
if __name__ == "__main__":
    import sys
    with open(sys.argv[1], newline="") as f:
        print(estimate(csv.DictReader(f)))
