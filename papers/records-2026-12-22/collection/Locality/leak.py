"""Bounds for controlled memory writes. Synthetic probabilities only."""
from itertools import product
from fractions import Fraction as F
from random import Random
import numpy as np
from scipy.optimize import linprog
from scipy.stats import binom

# Each hidden atom gives the first error, second error and whether memory
# supplies the signal. No independence among the three is imposed.
atoms = list(product((0, 1), repeat=3))
rows = np.array([[1, b, e, t, int(b == e),
                  1 - e if t else int(b == e),
                  e if t else int(b == e)] for b, e, t in atoms], dtype=float).T
one, first, second, path, sham, plus, minus = rows

def fit(b, e, s, p, m, slack=0.):
    # Optimise over all eight population fractions, including interventions
    # allowed arbitrary arm-wise score perturbations within the bound.
    A = np.stack((sham, plus, minus))
    y = np.array([s, p, m])
    def bound(sig):
        res = linprog(sig*path, A_ub=np.vstack([A,-A]),
                      b_ub=np.r_[y+slack,-y+slack], A_eq=rows[:3],
                      b_eq=[1,b,e], bounds=(0,None), method="highs")
        if res.status == 2:
            return None
        assert res.success
        return sig*res.fun
    return bound(1), bound(-1)

def formula(b, e, s, p, m):
    w = (s+b+e-1)/2
    c00, c11, c10, c01 = 1-s-e+w, w, s-w, e-w
    a, d = p-s, s-m
    if min(c00,c11,c10,c01,c00-a,c11+a,c10-d,c01+d) < -1e-11:
        return None, None
    return abs(a)+abs(d), 1-abs(p+e-1)-abs(e-m)

def test_formula():
    rng = Random(50)
    good, bad = 0, 0
    for k in range(240):
        w = np.array([rng.randrange(11) for _ in atoms])
        _,b,e,t,s,p,m = (rows@w)/sum(w)
        if k%2:
            p,m = rng.random(),rng.random()
        pred, fitval = formula(b,e,s,p,m), fit(b,e,s,p,m)
        if pred[0] is None:
            assert fitval == pred
            bad += 1
        else:
            assert np.max(np.abs(np.subtract(pred,fitval))) < 1e-9
            if not k%2:
                assert pred[0]-1e-9 <= t <= pred[1]+1e-9
            good += 1
    print('formula against population optimisation: feasible',good,'infeasible',bad)

def test_witnesses():
    # Interpolate the paper's three constructions over a rational grid.
    for j in range(41):
        L = F(j,100)
        s = max(F(3,5), F(17,25)-F(2,5)*L)
        p = max(F(3,5), F(4,5)-L)
        m = F(1,5)+L
        e = F(1,5)
        w = (s+2*e-1)/2
        cells = {(0,0):1-s-e+w,(0,1):e-w,(1,0):s-w,(1,1):w}
        selected = {(0,0):p-s,(1,0):s-m}
        dist = []
        for first_err,last_err,t in atoms:
            key = int(first_err==last_err), last_err
            x = selected.get(key, F(0))
            dist.append(x if t else cells[key]-x)
        assert min(dist)>=0 and sum(dist)==1
        vals = [sum(int(x)*y for x,y in zip(r,dist)) for r in rows]
        assert vals==[1,e,e,max(0,F(3,5)-2*L,F(2,5)-L),s,p,m]
        assert max(abs(s-F(17,25)),abs(p-F(4,5)),abs(m-F(1,5)))<=L
    print('exact sharp lower witnesses checked from 0 to 0.4 in steps of 0.01')

def size(delta):
    q = .2+delta
    p = .6-delta
    n = np.arange(1,10001)
    k = binom.ppf(.95,n,q).astype(int)+1
    a = binom.sf(k-1,n,q)
    b = binom.cdf(k-1,n,p)
    assert np.all(a<=.05+1e-12) and np.all(binom.sf(k-2,n,q)>.05-1e-12)
    i = np.flatnonzero(b<=.05)[0]
    print('%.2f %d %d %.8f %.8f'%(delta,n[i],k[i],a[i],b[i]))

if __name__ == '__main__':
    test_formula()
    test_witnesses()
    print('leakage lower upper')
    for j in range(9):
        r = .05*j
        lo,hi = fit(.2,.2,.68,.8,.2,r)
        assert abs(lo-max(0.,.6-2*r,.4-r))<1.e-9 and abs(hi-1)<1e-9
        print('%.2f %.2f %.2f'%(r,abs(lo),hi))
    # Simultaneous compatibility of both pure extremes at 20% leakage.
    assert np.allclose(fit(.2,.2,.6,.7,.4,.2), [0.,1.])
    print('leakage n threshold false_persistence false_feedback')
    for d in [0.,.05,.1,.15,.18,.19]:
        size(d)

