"""R184 Rigidity.md. Exact weighted polynomial and frontier checks, Python 3."""
from fractions import Fraction as F
from itertools import zip_longest


def trim(p):
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def plus(f, g, factor=1):
    return trim([a+factor*b for a,b in zip_longest(f,g,fillvalue=0)])


def times(f, g):
    ans = [F(0)]*(len(f)+len(g)-1)
    for i,a in enumerate(f):
        for j,b in enumerate(g):
            ans[i+j] += a*b
    return trim(ans)


def quotient_rem(f, g):
    p = list(f)
    q = [F(0)]*max(1,len(p)-len(g)+1)
    while len(p) >= len(g) and p != [0]:
        k = len(p)-len(g)
        q[k] = F(p[-1],g[-1])
        p = plus(p, [0]*k+g, -q[k])
    assert plus(times(q,g),p) == f
    return trim(q), p


def interp0(f, W, P):
    """Interpolate f/W at the roots of P and evaluate that polynomial at zero."""
    if len(W) == 1:
        out = quotient_rem(f,P)[1]
    else:
        # Choose c so f-cP vanishes at the unique root of W.
        c = F(quotient_rem(f,W)[1][0], quotient_rem(P,W)[1][0])
        r, err = quotient_rem(plus(f,P,-c),W)
        assert err == [0]
        out = quotient_rem(r,P)[1]
    assert quotient_rem(plus(times(W,out),f,-1),P)[1] == [0]
    return out[0]


def trial(n,t):
    # Re and Im/sin(theta) of exp(i*k*theta), y=(1-cos(theta))/2.
    T = {0:[1], 1:[1,-2], -1:[1,-2]}
    S = {0:[0], 1:[1], -1:[-1]}
    for k in range(2,n+1):
        for f in (T,S):
            f[k] = plus(times([2,-4],f[k-1]),f[k-2],-1)
    a = (t-1)/(t+1)
    def poly(f):
        z = plus(plus(f[n],f[n-1],-2*a),f[n-2],a*a)
        return [v/(1-a)**2 for v in z]
    R, Z = poly(T), poly(S)
    lam = t*t-1
    W = trim([1,lam])
    assert plus(times(R,R),times([0,4,-4],times(Z,Z))) == times(W,W)
    assert R[0] == 1 and lam-R[1] == 2*(n-1+t)**2
    # Positive contact nodes are precisely the roots of (y-1)*Z.
    P = times([-1,1],Z)
    assert len(P) == n+1 and P[0] != 0
    # At the roots R/W is (-1)^j, opposite to the interpolation weight sign.
    total = 1-interp0(R,W,P)
    numer = plus(W,R,-1)
    assert numer[0] == 0
    cost = interp0(numer[1:],W,P)
    assert total == 2*(n-1+t)/t
    assert cost == 2*(n-1+t)*(n-1+1/t)
    assert cost+lam*total == 2*(n-1+t)**2
    # Normalize A=V=1. The arbitrary physical scales restore by homogeneity.
    h = 2*(n-1+t)**2
    first = 1+cost/h
    b = n-1+(t+1/t)/2
    assert h*first**2 == 8*b*b and first*total == 4*b/t
    return b,first*total


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    for n in (1,2,3,4,5,6,7,8,12,16,24,32):
        values = [trial(n,t) for t in map(F,("1","5/4","2","5","1000"))]
        assert values[0] == (n,4*n)
        assert all(u[0] < v[0] and u[1] > v[1] > 2 for u,v in zip(values,values[1:]))
        print(f"L={n+2:2}, n={n:2} | e Var(X) / (A V^2) at t=1,2,5:",
              *(values[k][1] for k in (0,2,3)))
    print("60 exact polynomial and interpolation checks passed, including irrational nodes.")
