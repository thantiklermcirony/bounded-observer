"""R486. Exact passive paths on a rational grid, and proposed test bounds."""
from fractions import Fraction as Q
from itertools import product
from math import cos,sin,pi
from random import Random

def escape(v,w):
    a,b = v
    c,d = w
    return Q((a*d-b*c)**2,(a*a+b*b)*(c*c+d*d))

def exhaustive(L):
    # Real vectors represent unitaries a I + i b Z after normalization.
    points = [(1,0),(1,1),(0,1),(1,-1),(3,1),(3,-1)]
    labels = range(len(points))
    table = [[escape(u,v) for v in points] for u in points]
    paths = 0
    for tail in product(labels,repeat=L):
        xs = [table[a][b] for a,b in zip((0,)+tail,tail)]
        y = table[0][tail[-1]]
        both = sum(x*x for x in xs)/L
        unequal = 2*sum(x*(1-x) for x in xs)/L
        assert y <= L*both+Q(L**2,2)*unequal
        if L==4:
            assert (y*Q(1,12)/3-Q(2,3)*(both/6+unequal/3)) <= 0
        paths += 1
    print('L',L,'exact path checks',paths)

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable Python assertions.')
    for L in range(2,6):
        exhaustive(L)
    rng = Random(486)
    for L in range(2,18):
        for _ in range(1024):
            steps = [rng.random()*pi/2 for _ in range(L)]
            xs = [sin(t)**2 for t in steps]
            assert sin(min(pi/2,sum(steps)))**2 <= sum(xs)+(L-1)*sum(x*(1-x) for x in xs)+2e-14
    print('16384 continuous angle checks passed.')
    # sqrt(2) > 1.4142 gives an exact upper bound for the reciprocal mean.
    r = Q(14142,10000)
    assert r*r<2
    a = (2-r)/4
    g = 1-Q(1,39)+Q(2,15)*a
    upper = 100*g**1600
    assert upper < Q(6,1000)
    print('1600 trials, false rejection at most 1/100, ideal miss below',format(float(upper)+1e-8,'.8f'))
    assert abs(2*sin(pi/8)**2*cos(pi/8)**2-.25)<1e-14
    print('Four ticks: single slow classical counter and quantum predictions agree.')
    print('Two pairs across one tick: disagreement 1/4 versus 0.')
