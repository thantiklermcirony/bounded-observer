"""A forecast from returning trials. All times use one common unit."""
from math import sin, cos, acos, atan2, sqrt, exp, pi, atan, isfinite

def three(initial, mirror, rescue):
    if not all(isfinite(x) and x>0 for x in (initial,mirror,rescue)):
        raise ValueError("Need three positive rates.")
    return 2*(atan(initial/mirror)+atan(rescue/mirror))/mirror

def from_returns(t0, step, times, rescue, mirror=None):
    """Times oldest to latest, measured from pulse end to fixed level.
    For a known pulse clock supply three times and mirror=twice that clock.
    Otherwise supply four times. Returns deadline, pulse clock, cross-ratio.
    """
    n = 4 if mirror is None else 3
    if (len(times)!=n or min(t0,step,rescue)<=0 or min(times)<=0
        or not all(isfinite(x) for x in [t0,step,rescue,*times])
        or not all(b>a for a,b in zip(times,times[1:]))):
        raise ValueError("Need positive inputs and strictly increasing return times.")
    y = [exp(rescue*(t-times[-1])) for t in times]
    if not all(b>a for a,b in zip(y,y[1:])):
        raise ValueError("Insufficient numerical resolution.")
    C = None
    if mirror is None:
        a,b,c,d=y
        C = (a-c)*(b-d)/((a-d)*(b-c))
        if not isfinite(C) or C<=4/3:
            raise ValueError("No positive real pulse clock on the first passage branch.")
        h = acos(sqrt(C/(4*(C-1))))
    else:
        h = mirror*step/2
    if not 0<h<pi/(n-1):
        raise ValueError("Invalid sampling step.")
    q = (y[-1]-y[-2])/(y[-2]-y[-3])
    p = atan2(sin(2*h),q-cos(2*h))
    w = h/step
    T = t0+(n-1)*step+p/w
    if not (0 < w*T < pi and 0<p<pi):
        raise ValueError("Outside the first passage branch.")
    return T, w, C

def affine_prediction(f1, r1, f2, r2, ini, a, rescue):
    """Knob is measured from the fold. r1,r2 are rates at f1,f2."""
    if min(f1,r1,f2,r2,ini,a,rescue)<=0 or f1==f2:
        raise ValueError("Two distinct positive calibration levels required.")
    s1, s2 = r1*r1/(4*f1), r2*r2/(4*f2)
    beta = (s2-s1)/(f2-f1)
    k = s1-beta*f1
    if k<=0: raise ValueError("Wrong direction or non-simple fold.")
    C = lambda f: 1+beta*f/k
    if min(C(f) for f in (ini,rescue,a,-a))<=0:
        raise ValueError("Control outside the specified branch.")
    w = sqrt(k*a*C(-a))
    sections = [sqrt(k*f/C(f)) for f in (ini,rescue)]
    T = sum(atan(x*C(-a)/w) for x in sections)/w
    return T,w,k,beta

def held_out(t0, step, times, rescue, when):
    """Predict time from pulse end to the same return marker on another trial."""
    from math import log
    T,w,_=from_returns(t0,step,times,rescue)
    if not t0<=when<T: raise ValueError("Outside observed-to-boundary interval.")
    def coord(t):
        angle=w*(T-t)
        return cos(angle)/sin(angle)
    y0=exp(rescue*(times[0]-times[1]))
    Y=y0+(1-y0)*(coord(when)-coord(t0))/(coord(t0+step)-coord(t0))
    if Y<=0: raise ValueError("No valid recovery on this branch.")
    return times[1]+log(Y)/rescue
