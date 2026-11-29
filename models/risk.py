import random
def simulate(base, risks, trials=10000, seed=42):
    """Independent Bernoulli risks; impacts are triangular low/mode/high."""
    if base<0 or trials<1: raise ValueError("Invalid baseline or trials")
    for p,lo,mode,hi in risks:
        if not (0<=p<=1 and 0<=lo<=mode<=hi): raise ValueError("Invalid risk")
    rng=random.Random(seed)
    values=sorted(base+sum(rng.triangular(lo,hi,mode) for p,lo,mode,hi in risks if rng.random()<p) for _ in range(trials))
    return {f"P{p}":values[round((trials-1)*p/100)] for p in (10,50,80,90)}
