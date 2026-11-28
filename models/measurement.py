from decimal import Decimal as D
def net_wall(length,height,openings=()):
    """Geometric area only; apply applicable NRM2 rules separately."""
    l,h=map(lambda x:D(str(x)),(length,height))
    if min(l,h)<=0: raise ValueError("Invalid dimensions")
    area=l*h
    for width,height in openings:
        w,t=map(lambda x:D(str(x)),(width,height))
        if min(w,t)<=0: raise ValueError("Invalid opening")
        area-=w*t
    if area<0: raise ValueError("Openings exceed wall area")
    return area
