"""Measured quantities and auditable extensions; not a complete NRM2 implementation."""
from decimal import Decimal as D, ROUND_HALF_UP
def extend(rows):
    result=[]
    seen=set()
    for row in rows:
        code=row["id"]
        if code in seen: raise ValueError("Duplicate item")
        seen.add(code)
        q,r= D(str(row["quantity"])),D(str(row["rate"]))
        if not q.is_finite() or not r.is_finite() or min(q,r)<0: raise ValueError("Invalid quantity or rate")
        result.append(dict(row,amount=(q*r).quantize(D("0.01"),rounding=ROUND_HALF_UP)))
    return result
