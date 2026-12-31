"""Independent scalar checks of the conditional storage model. Standard library only."""
from math import exp, expm1, fsum, isclose, log, log1p
from itertools import combinations
from fractions import Fraction


def policy(B, a, x):
    xs = []
    for _ in range(B):
        xs.append(x)
        x *= (1+(1+1/a)*x)**(-1/(1+a))
    return xs


def cost(xs, a):
    # Direct race between the two clocks, nu = H*mu = 1.
    alive = 1.
    time = []
    for x in xs:
        step, loss = x**a, x**(a+1)
        time.append(alive/(step+loss))
        alive *= step/(step+loss)
    return alive, fsum(time)


def optimum(B, a, p):
    lo, hi = 0., 1/p-1
    for _ in range(64):
        mid = (hi+lo)/2
        if fsum(log1p(x) for x in policy(B,a,mid)) < -log(p):
            lo = mid
        else:
            hi = mid
    xs=policy(B,a,hi)
    assert all(0<x<=1. for x in xs)
    prob,t = cost(xs,a)
    assert isclose(prob,p,rel_tol=2e-10)
    z=expm1(-log(p)/a)
    L=B**(a+1)/(a*z)**a
    fixed=expm1(-log(p)/B)
    plain=(1-p)*fixed**(-1-a)
    assert isclose(cost([fixed]*B,a)[1],plain,rel_tol=2e-10)
    assert p**((a+1)/B)*L <= t*(1+1e-10)
    assert t<=min(plain,L)*(1+1e-10)
    for x,y in zip(xs,xs[1:]):
        assert isclose((1+a)*x**(-a)+a*x**(-1-a),a*y**(-1-a))
        assert x>y
    return t,L,plain


def rational_grid(B, a):
    # Fractional survival grid, no use of the stationary equations.
    best=None
    count=0
    for mids in combinations(range(17,32),B-1):
        s=[Fraction(i,32) for i in (32,*reversed(mids),16)]
        val=sum(y**(a+1)/(x-y)**a for x,y in zip(s,s[1:]))
        if best is None or val<best:
            best=val
        count+=1
    t=optimum(B,a,.5)[0]
    assert t<=float(best)*(1+1e-10)
    return count


def check_feedback():
    # A stage that changes the knob once at a deterministic waiting time.
    count=0
    for a in [.25,.75,1.,2.,3.]:
        for x in [.1,.5,.9]:
            for y in [.1,.5,.9]:
                for t in [.125,2.,8.]:
                    r=x**a*(1+x)
                    tail=exp(-r*t)
                    w=-expm1(-r*t)
                    s=w/(1+x)+tail/(1+y)
                    elapsed=w/r+tail/(y**a*(1+y))
                    same=(1-s)/s
                    assert s*same**(-a)<=elapsed*(1+1e-8)
                    count+=1
    return count


if __name__=='__main__':
    total=0
    for B in [1,2,3,5,27,81,273,1000]:
        for a in [.25,.5,1.,1.5,2.,4.]:
            for p in [.5,.75,.95,.99,.999]:
                optimum(B,a,p)
                total+=1
    print(total,"optima checked against race hazards, derivative, fixed and time bounds")
    print(sum(rational_grid(B,a) for B in [2,3,4,5] for a in [1,2]),"exact survival-grid policies compared")
    print(check_feedback(),"piecewise waiting policies checked")
    print("a=1, p=0.95, nu=H*mu=1. Synthetic times.")
    print("steps   lower    optimum    upper    fixed")
    for B in [1,3,27,81,378,2754]:
        t,L,plain=optimum(B,1.,.95)
        print(B,*[f"{y:.4f}" for y in [.95**(2/B)*L,t,L,plain]])
