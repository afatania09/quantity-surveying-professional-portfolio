from decimal import Decimal as D
def strip_foundation(length, trench_width, depth, concrete_width, thickness):
    """Net non-overlapping centreline length supplied by measurer; geometric quantities only."""
    l,w,d,c,t=map(lambda x:D(str(x)),(length,trench_width,depth,concrete_width,thickness))
    if not all(x.is_finite() and x>0 for x in (l,w,d,c,t)) or c>w or t>d:
        raise ValueError("Invalid foundation geometry")
    return {"excavation_m3":l*w*d,"concrete_m3":l*c*t,"remaining_void_m3":l*w*d-l*c*t}
