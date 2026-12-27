"""Two gap settings, no positions or timestamps. Synthetic limiting-law data."""

from math import asin, inf, log, pi, sin, sqrt, tan

import numpy as np


def flip(t):
    """Duration t in units of the common upper bound D."""
    return sin(pi*t/2)**2


def duration(p):
    return 2*asin(sqrt(p))/pi


def excess(k):
    if k >= 1:
        return inf
    q = sqrt(1-k)
    return (1-q)**2/q


def tangent():
    left, right = pi/3, pi/2
    for _ in range(55):
        t = (left+right)/2
        if tan(t) < 3*t:
            left = t
        else:
            right = t
    return sin(t)**2


W0 = tangent()


def envelope(w):
    return duration(w)**2 if w >= W0 else duration(W0)**2*(w/W0)**3


def probabilities(dt, dx, rays):
    """Mixture of ordered incoming rays, fully exposed, D = 1."""
    m = a = b = weight = 0.
    for u, v, w in rays:
        assert -1 < v < u < 1 and w > 0
        t = (dx-v*dt)/(u-v)
        r = t-dt
        assert 0 < t <= 1+1e-12 and 0 < r <= 1+1e-12
        x = t*sqrt(1-u*u)
        y = r*sqrt(1-v*v)
        k = 2*(u-v)/((1+u)*(1-v))
        assert abs((x-y)**2-x*y*excess(k)-(dt*dt-dx*dx)) < 2e-12
        weight += w
        m += w*k
        a += w*k*flip(x)
        b += w*k*flip(y)
    return m/weight, a/m, b/m


def mono(m, a, b):
    """Conservative interval for one ray with known unit exposure."""
    x, X = map(duration, a)
    y, Y = map(duration, b)
    lo = max(0., x-Y, y-X)**2-X*Y*excess(m[1]) if m[1] < 1 else -inf
    hi = max((u-v)**2-u*v*excess(m[0]) for u in (x, X) for v in (y, Y))
    return lo, hi


def mixture(m, a, b, cap, exposure=1.):
    """Bounds on S/D^2, with both coordinate flight times at most D."""
    assert 0 < cap <= 1 and 0 <= exposure <= 1
    lo, hi = -4., 1.
    w = max(0., a[0]+b[0]-1)
    if w > 0:
        hi = 1-w-envelope(w)*excess(m[0])
    d = max(0., a[0]-b[1], b[0]-a[1])
    j = duration(d)**2
    if exposure > 0 and j > (1+cap)**2*m[1]/exposure:
        z = (1+cap)**2
        lo = (1-cap)*j*(j-z*m[1]/exposure)/(4*z)
        # For cap = 1, zero is a strict lower endpoint.
    return lo, hi


def band(x, n, alpha, bias):
    """Angular Chernoff band with a four-quantity union bound."""
    if not n:
        return 0., 1.
    theta = asin(sqrt(x/n))
    margin = sqrt(log(8/alpha)/n)
    return (max(0., sin(max(0., theta-margin))**2-bias),
            min(1., sin(min(pi/2, theta+margin))**2+bias))


def trial(rng, probs, n, bias=0., alpha=.05):
    m, a, b = probs
    hits = rng.binomial(n, m, 2)
    flips = rng.binomial(hits, [a, b])
    rates = [band(x, n, alpha, bias) for x in hits]
    gap = [band(x, y, alpha, bias) for x, y in zip(flips, hits)]
    mass = max(z[0] for z in rates), min(z[1] for z in rates)
    return tuple(map(int, [hits[0], flips[0], hits[1], flips[1]])), (mass, *gap)


def fmt(values):
    return ' '.join(f'{v:.6f}' for v in values)


def report(name, dt, dx, rays, cap, n, bias, seed, single=False):
    p = probabilities(dt, dx, rays)
    true = dt*dt-dx*dx
    assert all(max(abs(u), abs(v)) <= cap for u, v, _ in rays)
    exact = [(x, x) for x in p]
    method = mono if single else lambda *boxes: mixture(*boxes, cap)
    low, high = method(*exact)
    assert low-1e-12 <= true <= high+1e-12
    print(name, 'true', fmt([true]), 'M A B', fmt(p))
    print('population interval', fmt((low, high)))
    rng = np.random.default_rng(seed)
    covered = certified = wrong = empty = 0
    runs = 2000
    for i in range(runs):
        counts, bands = trial(rng, p, n, bias)
        lo, hi = method(*bands)
        if i == 0:
            print('n per setting', n, 'bias', bias, 'hits flips by arm', *counts)
            print('first interval', fmt((lo, hi)))
        if bands[0][0] > bands[0][1] or lo > hi:
            empty += 1
            continue
        covered += lo <= true <= hi
        certified += (lo > 0 and true > 0) or (hi < 0 and true < 0)
        wrong += (lo > 0 and true < 0) or (hi < 0 and true > 0)
    print('runs covered sign wrong empty', runs, covered, certified, wrong, empty)


def population_stress():
    """5,000 placements with 2 to 5 independently selected eligible pairs."""
    from random import Random
    rnd=Random(937)
    counts=[0,0]
    for n in range(5000):
        dt,dx=(rnd.uniform(.36,.67),rnd.uniform(.045,.12)) if n%2 else (rnd.uniform(-.25,.25),rnd.uniform(.28,.62))
        if rnd.random()<.5:dt=-dt
        rays=[]
        while len(rays)<2+n%4:
            u,v=sorted((rnd.uniform(-.88,.88),rnd.uniform(-.88,.88)), reverse=True)
            if u-v<.0001:continue
            t=(dx-v*dt)/(u-v)
            if min(t,t-dt)>0 and max(t,t-dt)<1:rays.append((u,v,rnd.uniform(.2,1.)))
        m,a,b=probabilities(dt,dx,rays)
        e=rnd.uniform(.2,1.)
        lo,hi=mixture((m*e,m*e),(a,a),(b,b),.88,e)
        assert lo-1e-11<=dt*dt-dx*dx<=hi+1e-11
        counts[n%2]+=1
    print("Population checks passed, space and time",*counts)


def main():
    population_stress()
    report('single', 0., .8, [(.4, -.4, 1)], .5, 200, .005, 101, True)
    report('mixed space', 0., .8, [(.4, -.4, 1), (.45, -.36, 1)],
           .5, 500, .005, 102)
    report('mixed time', .65, .0805, [(.11, .08, 1), (.108, .07, 1)],
           .25, 3000, .005, 103)
    print('near saturation at equal duration 0.01')
    for t in (.25, .75):
        v = sqrt(1-(.01/t)**2)
        k = 1-((1-v)/(1+v))**2
        print('flight', t, 'S', fmt([-4*(v*t)**2]), 'miss', f'{1-k:.8g}',
              'no miss in 4000', fmt([k**4000]))
    # Invisible phases leave both ternary laws unchanged at every setting.
    for a, b in ((.1, .1), (.4, .1)):
        k = .75
        print('zero visibility', a, b, 'S', fmt([(a-b)**2-a*b*excess(k)]),
              'observed probabilities', fmt([k/2, k/2, 1-k]))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    main()
