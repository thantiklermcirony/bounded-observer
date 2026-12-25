"""R178. Three finite plateaus. Exact rational bounds precede floating illustrations."""
from fractions import Fraction as Q
from math import sqrt, sin, cos, isqrt

qs = (Q(1,32), Q(257,64), Q(8))
assert sum(qs[::2]) == 2*qs[1]
trial = ((Q(1,8), 2), (Q(32), 1))
control = ((Q(1), 48),)
def root_bounds(r):
    n = 10**9
    a = isqrt(r.numerator*n*n//r.denominator)
    lo,hi = Q(a,n),Q(a+1,n)
    assert lo**2 <= r < hi**2
    return lo,hi

def bounds(q):
    lo,hi = Q(0),Q(0)
    for b,k in trial:
        amp = Q(k**3)/((1+b)*(q+1/b)**2)
        l,u = root_bounds(1+b)
        lo += amp/u
        hi += amp/l
    return lo,hi

assert bounds(qs[0])[0]*Q(83,100)**2 > 1
assert bounds(qs[1])[1]*Q(462,100)**2 < 1
assert bounds(qs[2])[0]*Q(617,100)**2 > 1
assert 2*462 == Q(132,100)*(83+617)
F2 = Q(11*75,9*74)
assert F2 < Q(1113,1000)**2 < Q(23,20)**2
assert Q(13,10)**2 > Q(1168,1000)**2*F2
print("Exact bounds passed. Ideal ratio > 1.32 for the example.")
print("At <= 10% response error and omega*t <= 1/5, one speed < 1.113. Ideal >= 1.30 implies measured > 1.168.")

def plateau(model,t):
    energies, ys, zmax = [], [], 0
    for q in map(float,qs):
        response, e = 0, 0
        for b,k in model:
            b = float(b)
            ms,mq = 1+b,1+b*q
            angle = k*t/sqrt(mq)
            zmax = max(zmax,angle)
            response += k**3/ms**1.5/(q+1/b)**2*(sin(angle)/angle)**2
            # Propagate Q,P covariance from the s=1 ground state.
            r = k*sqrt(ms)
            c,s = cos(angle),sin(angle)
            u = k*sqrt(mq)
            q2 = (c*c/r+s*s*r/u**2)/2
            p2 = (c*c*r+s*s*u*u/r)/2
            e += (p2/ms+k*k*q2-k/sqrt(ms))/2
        assert abs(response*t*t*(q-1)**2/4-e) < 1e-10*max(1,e)
        energies.append(e)
        ys.append(1/sqrt(response))
    ratio = 2*ys[1]/(ys[0]+ys[2])
    print(f"t {t:.3f}   max angle {zmax:.6f}   ratio {ratio:.7f}")
    print("Energies", " ".join(f"{x:.8f}" for x in energies))
    return ratio,zmax

T,z = plateau(trial,.1)
assert z <= .2 and 1.323 < T < 1.324
T,z = plateau(control,.1)
assert z > 4 and 1.326 < T < 1.327
T,z = plateau(control,.004)
assert z <= .2 and 1/sqrt(F2) <= T <= sqrt(F2)
print("PASS. Last two rows use one fast mode. All data simulated.")
