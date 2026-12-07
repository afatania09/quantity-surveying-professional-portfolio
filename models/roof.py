import math
def gable(length,span,pitch):
    if not all(math.isfinite(x) for x in (length,span,pitch)) or min(length,span)<=0 or not 0<pitch<90:
        raise ValueError("Invalid roof geometry")
    slope=span/2/math.cos(math.radians(pitch))
    return dict(slope=slope,covering=2*length*slope,ridge=length,eaves=2*length,verges=4*slope)
