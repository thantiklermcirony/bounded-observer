"""Compare the two circuit converses for a biased qubit stream."""
from math import log, log2, log1p, exp, isclose


def divergence(alpha):
    top = log2(1.5)
    if alpha == 0:
        return top
    return top + alpha*(log2(.75)+log1p(exp(-(1+1/alpha)*log(3)))/log(2))


def threshold(u):
    # u = depth / log2(N). Rate in bits per output.
    lo,hi = 0.,1.
    for _ in range(62):
        mid = (lo+hi)/2
        if mid < divergence(2*u*mid):
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def objective(x,u):
    kl=sum(t*log2(t/p) for t,p in [(x,.75),(1-x,.25)] if t)
    return (1+x*log2(.75)+(1-x)*log2(.25))/(1+2*u*kl)


if __name__ == "__main__":
    print("depth/log2(N)   boundary    disjoint    optimal high fraction")
    last=1
    for u in (0,.0625,.125,.25,.5,1,2,4,8,16,32,64):
        r = threshold(u)
        x = 1/(1+3**(-1-1/(2*u*r))) if u else 1.
        assert isclose(r,objective(x,u),abs_tol=2e-13)
        assert r + 1e-12 >= max(objective(i/10000,u) for i in range(10001))
        assert last > r >= divergence(2*u)-1e-12
        print(f"{u:12g} {divergence(2*u):12.8f} {r:12.8f} {x:22.8f}")
        last=r
    print("Unrestricted asymptotic cost",f"{objective(.75,0):.8f}")
