from decimal import Decimal as D
def cashflow(total, weights):
    total=D(str(total))
    w=[D(str(x)) for x in weights]
    if total<0 or not w or min(w)<0 or sum(w)<=0: raise ValueError("Invalid inputs")
    amounts=[(total*x/sum(w)).quantize(D(".01")) for x in w]
    amounts[-1]+=total-sum(amounts)
    return amounts
def final_account(original, approved_changes, omissions=0):
    return D(str(original))+sum((D(str(x)) for x in approved_changes),D(0))-D(str(omissions))
def payment(gross, retention_fraction, previously_certified):
    g,r,p=map(lambda x:D(str(x)),(gross,retention_fraction,previously_certified))
    if g<0 or not 0<=r<=1 or p<0: raise ValueError("Invalid inputs")
    return g*(1-r)-p
