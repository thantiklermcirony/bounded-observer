"""R535. Fixed-path comparison, adversarial rotations and finite thresholds.

Run python observer.py on Python 3.10+. Standard library only.
No empirical data. The decision-rule checks use exact rational arithmetic.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, sqrt


a = b = F(3, 4)
tau = F(4, 5)
B = a + (1-a)*b*b
h0 = F(29, 36)
s0 = h0 + b*b*(1-h0)
p0 = (h0 + b*(1-h0))**2
assert B == F(57, 64) and p0 == F(18769, 20736)


def dot(x, y):
    return sum(u*v for u, v in zip(x, y, strict=True))


def plus(x, y, scale=1.0):
    return [u+scale*v for u, v in zip(x, y, strict=True)]


def norm2(x):
    return dot(x, x)


def meanrow(rows):
    return [sum(col)/len(rows) for col in zip(*rows, strict=True)]


def close(x, y):
    assert abs(x-y) < 1e-12, (x, y)


def reflect(v, x):
    return plus(x, v, -2*dot(x, v)/norm2(v)) if norm2(v)>1e-25 else x


questions = list(product(range(2), repeat=3))
strategies = list(product(range(2), repeat=2))
# A strategy sends digit j, answers the other probe with the constant k.
win = [[i==j or (x,y)[i]==k for j,k in strategies] for x,y,i in questions]
assert all(sum(row)==3 for row in win)
assert all(sum(col)==6 for col in zip(*win))
words = list(product(range(2), repeat=2))
scores = [sum((m0,m1)[enc[2*x+y]][i]==(x,y)[i] for x,y,i in questions)
          for enc in product(range(2), repeat=4) for m0,m1 in product(words, repeat=2)]
assert len(scores)==256 and max(scores)==6


def construction(h, p):
    """Vectors per arm are scaled by sqrt(8), so the joint norm uses an average."""
    s = h+b*b*(1-h)
    assert s >= p > B
    h, p, s = float(h), float(p), float(s)
    q = (sqrt(a*h) + b*sqrt((1-a)*(1-h)))**2
    expected = (1-tau)*(s-sqrt(p*q)-sqrt((s-p)*(s-q)))/2
    y = [.5]*4
    zrows, wrows, erows, false, losses = [], [], [], [], []
    for hits in win:
        x = [sqrt(h/3) if hit else sqrt(1-h) for hit in hits]
        z = [val if hit else float(b)*val for val,hit in zip(x,hits)]
        e = [(hit-float(a))/sqrt(4*a*(1-a)) for hit in hits]
        assert sum(e)==0 or abs(sum(e))<1e-15
        close(norm2(x), 1)
        close(norm2(z), s)
        close(norm2(e), 1)
        close(dot(z,y), sqrt(q))
        close(dot(z,e), sqrt(s-q))
        # Arbitrary arm-controlled work reflection after undoing the score.
        goal = [sqrt(p)*u + sqrt(s-p)*v for u,v in zip(y,e)]
        v = plus(z, goal, -1)
        w = reflect(v, z)
        close(norm2(plus(w, goal, -1)), 0)
        close(norm2(w), s)
        zrows.append(z)
        wrows.append(w)
        erows.append(e)
        losses.append(norm2(plus(z, w, -1)))
        # A later forward that silently pre-reflects w will hide every loss.
        wrong = reflect(v, w)
        false.append(norm2(plus(z, wrong, -1)))
    close(norm2(meanrow(erows)), 0)
    close(norm2(meanrow(zrows)), q)
    close(norm2(meanrow(wrows)), p)
    close(sum(false), 0)
    dark = (1-tau)*sum(losses)/32
    close(dark, expected)
    return q, dark


def finite():
    rho, eta, lam = F(201,200), F(4,5), F(49,1000)
    l, u = F(51,56), F(17,12)
    assert 0 < eta < 1 < rho and 0 < l < 1 < u
    assert a/l+(1-a)/u==1
    # q <= l*h + u*b^2*(1-h) = slope*s + intercept
    slope = (l-u*b*b)/(1-b*b)
    intercept = b*b*(u-l)/(1-b*b)
    assert slope+intercept==l and slope*b*b+intercept==u*b*b
    A = 1/eta-1/rho
    H = 2-eta-1/eta-(rho-eta)*slope
    K = -(rho-eta)*intercept
    g = [K, K+H+A/tau, K+H, K+H-4/(1-tau)]
    factors = [1+lam*x for x in g]
    assert all(v>0 for v in factors)
    print('Multipliers in order: filter fail, return, other, dark')
    for f in factors:
        print(f'{f} = {float(f):.12f}')
    w = [1-s0, tau*p0, s0-tau*p0, F(0)]
    assert sum(w)==1 and min(w)==0
    mu = sum(x/f for x,f in zip(w, factors))
    assert mu < F(9999,10000)
    print(f'Ideal mean reciprocal {float(mu):.13f} < 9999/10000')
    # Exact inequality (1/mu)^N > 2000 by a positive binomial truncation.
    n = 76005
    lower = sum(comb(n,k)*(1/mu-1)**k for k in range(32))
    assert lower>2000
    print(f'At N={n}, first 32 binomial terms total {float(lower):.9f} > 2000')
    print('False pass <= 1/100, ideal miss < 1/20 under the stated assumptions')


if __name__=='__main__':
    print('All 256 one-bit rules score at most six. Four balanced rules checked.')
    q, dark = construction(h0,p0)
    print(f'Reference h={h0}, s={s0}, p={p0}, B={B}, direct={tau*p0}')
    print(f'At reference s,p: q ceiling {q:.12f}, sharp dark floor {dark:.12f}')
    n = 0
    for i in range(1, 101):
        p = B+(1-B)*F(i,100)
        for j in range(101):
            s = p+(1-p)*F(j,100)
            h = (s-b*b)/(1-b*b)
            construction(h,p)
            n += 1
    print(f'{n} sharp constructions checked, including the false later forward')
    print('Copied probe and false undo: p=1, dark=1/20 with valid later forward')
    x = [[float(k==i) for k in range(2)] for _,_,i in questions]
    w = [[1.,0.] for _ in questions]
    close(norm2(meanrow(x)), .5)
    close(norm2(meanrow(w)), 1)
    close((1-tau)*sum(norm2(plus(v,u,-1)) for v,u in zip(x,w))/32, F(1,20))
    finite()
