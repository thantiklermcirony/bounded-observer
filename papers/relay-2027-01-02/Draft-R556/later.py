"""Exact later contact scores. Uses Python standard library only."""
from fractions import Fraction as Q
from collections import defaultdict
from math import ceil, comb, factorial, log


def scores(L, N, a, m, W, cap=60):
    """Integer inputs in one common unit. Propagate W^j T_j(H/W)."""
    assert 2*(a+m) <= W and 0 <= m and 0 < a
    assert L+N//2 <= cap
    v, u = {(1,L-1):1}, {}
    seq = [Q(1)]
    for j in range(1,N+1):
        w = defaultdict(int)
        for (x,y),z in v.items():
            if not z:
                continue
            for i,l in ((x,y),(y,x)):
                if i>1:
                    w[tuple(sorted((i-1,l+1)))] += a*z
                if i==1 and x+y<cap:
                    w[tuple(sorted((2,l)))] += m*z
                if i==2:
                    w[tuple(sorted((1,l)))] += m*z
        if j>=2:
            w = {s:2*w.get(s,0)-W**2*u.get(s,0) for s in set(w)|set(u)}
        u,v = v,w
        seq.append(Q(v.get((1,L-1),0), W**j))
    return seq


def bernstein(values):
    """Grid i/n to Bernstein form via Newton differences and degree elevation."""
    n = len(values)-1
    dif = values[:]
    power = [Q(0)]*(n+1)
    basis = [Q(1)]
    for j in range(n+1):
        for k,b in enumerate(basis):
            power[k] += dif[0]*b/factorial(j)
        dif = [y-x for x,y in zip(dif,dif[1:])]
        basis = [n*x-j*y for x,y in zip([0]+basis,basis+[0])]
    out = [sum(power[j]*Q(comb(i,j),comb(n,j)) for j in range(i+1))
           for i in range(n+1)]
    for i,y in enumerate(values):
        assert y*n**n == sum(out[j]*comb(n,j)*i**j*(n-i)**(n-j) for j in range(n+1))
    return out


def count(delta):
    return ceil(16*log(20)/float(delta)**2)


def run():
    A, B = [scores(L,49,4,1,10) for L in (35,36)]
    gaps = [x-y for x,y in zip(A,B)]
    assert not any(gaps[:33]) and gaps[33] == Q(4,5)**33/2
    assert max(range(50),key=lambda j:abs(gaps[j])) == 46
    assert count(gaps[33]) == 477247686 and count(-gaps[46]) == 83
    print("W=5. n, mean at 35, mean at 36, raw gap, sufficient readings per arm")
    for j in (33,45,46,48):
        print(j, *(f"{float(x):.12f}" for x in (A[j],B[j],gaps[j])),count(gaps[j]))
    print("W=5.1. n=48. Making link independently in [0.45,0.55].")
    N = 48
    bounds = []
    for L in (35,36):
        values = [scores(L,N,200*N,45*N+10*i,510*N)[N] for i in range(N+1)]
        b = bernstein(values)
        bounds.append((min(b),max(b)))
        print(L,"Bernstein min, max",f"{float(min(b)):.12f}",f"{float(max(b)):.12f}")
        for i in (0,1,2):
            # Direct values between interpolation points.
            x = Q(2*i+1,8)
            r = scores(L,N,1600,360+10*(2*i+1),4080)[N]
            assert r == sum(b[j]*comb(N,j)*x**j*(1-x)**(N-j) for j in range(N+1))
    lower = bounds[0][0]-bounds[1][1]
    print("Exact lower bound",lower)
    print("Lower bound",f"{float(lower):.12f}")
    target = Q(3,4)
    assert lower > target
    threshold = -Q(7,20)
    assert bounds[0][0]-threshold > target/2 and threshold-bounds[1][1] > target/2
    print("Using 3/4, sufficient per state",count(target))
    eta = Q(1,10000)
    margin = target - 4*N*N*eta/Q(51,10)
    assert margin > 0
    for radius in (target/2,margin/2):
        print("Single-state classification guarantee",ceil(2*log(20)/float(radius)**2))
    print("With absolute energy error <= 0.0001, per state",count(margin))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    run()
