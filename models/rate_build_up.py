"""Resource-based unit rates. All inputs must have an evidence trail."""
from decimal import Decimal as D
def unit_rate(resources, overhead_profit="0.15"):
    total=D(0)
    for r in resources:
        q,p,w=map(D,(str(r["quantity"]),str(r["price"]),str(r.get("waste",0))))
        if min(q,p,w)<0: raise ValueError("Negative resource input")
        total+=q*p*(1+w)
    markup=D(overhead_profit)
    if markup<0: raise ValueError("Negative markup")
    return {"direct":total,"markup":total*markup,"rate":total*(1+markup)}
def rebase(rate,old_index,new_index):
    r,o,n=map(lambda x:D(str(x)),(rate,old_index,new_index))
    if o<=0 or n<=0 or r<0: raise ValueError("Invalid index or rate")
    return r*n/o
