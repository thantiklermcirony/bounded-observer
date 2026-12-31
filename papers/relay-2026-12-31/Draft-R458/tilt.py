"""R458. Finite circuit tests for a 75/25 stream. Standard library."""
from math import log, log1p, exp, sqrt, ceil


def h(p):
    return -p*log(p)-(1-p)*log1p(-p) if 0 < p < 1 else 0.


ln2 = log(2)
g = log(3)
H = h(.75)
minimum = ln2-H


def G(x):
    z = min(x,.75)
    return h(z)+g*z


def inverse(required):
    if required <= 0:
        return 0.
    low,high = 0.,.75
    for _ in range(52):
        mid=(low+high)/2
        if G(mid) < required:
            low=mid
        else:
            high=mid
    assert G(low) <= required+2e-14 <= G(high)+4e-14
    return low


def lower(L,beta,lam,delta):
    z=.75**beta+.25**beta
    gain = H-h(.75**beta/z)-delta
    factor=beta/(1-lam)
    logC=2*log(factor)+L*(lam*g+(beta-1)*log(.75)-log(z))
    if lam:
        logC+=ln2
    return inverse(gain)*exp(-logC)/L


def gap(L,beta):
    # Unfiltered, vanishing total variation, solve for the rate excess.
    lo,hi=0.,H
    for _ in range(46):
        mid=(lo+hi)/2
        if mid < lower(L,beta,0.,mid):
            lo=mid
        else:
            hi=mid
    return lo


def grid():
    print("Unfiltered lower bounds in bits per output, vanishing whole-word TV")
    print("depth  L     beta      necessary extra     total rate")
    for t in range(11):
        L=1<<t
        best=max((gap(L,1+i/L/10),1+i/L/10) for i in range(1,81))
        print(f"{t:5} {L:4} {best[1]:9.5f} {best[0]/ln2:18.9g} {(best[0]+minimum)/ln2:15.10f}")

def finite():
    N=10**9
    n=188850000
    delta=n/N*ln2-minimum
    lam=1/800
    eta=.000115
    beta=1.5
    gap=lower(8,beta,lam,delta)
    print("Finite calculation, optimized inverse at fixed tilt")
    print(f"extra nats per output {delta:.12f}")
    print(f"necessary filtered slack {gap:.12f}")
    e1 = 2*N*(eta/g)**2
    e2 = lam*N*(gap-delta-eta)
    print(f"ideal miss exponent {e1:.8f}, circuit hit exponent {e2:.8f}")
    print(f"upper overlap {exp(-e1)+exp(-e2):.8g}")
    assert min(e1,e2)>21


if __name__ == "__main__":
    grid()
    finite()
