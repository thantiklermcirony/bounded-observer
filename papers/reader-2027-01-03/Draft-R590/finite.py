"""R590 finite square certificate. Synthetic floating point replay in 2+1 dimensions.

The hidden cone enters only through a slack oracle. Neither random draws nor
external datasets are needed. This replay is not an interval arithmetic proof.
"""
from itertools import product
import numpy as np

n = 3
a = np.array([1., 1., 0.])
lo = .25*a
y = np.full(n, 4.)
nodes = np.array([.05, .25, .7, 1.])
weights = np.linalg.inv(np.vander(nodes, n+1, increasing=True))[2]
EYE = np.eye(n)
stats = dict(count=0, defect=0.)


def slack(x, i):
    """Available downward displacement of x along basis ray i."""
    u, v, w = x.T
    q = u*v + .5*(u+v)*w
    deriv = (v + .5*w, u + .5*w, .5*(u+v))[i]
    assert np.all(q > 0) and np.all(deriv > 0)
    return q/deriv


def move(x, i):
    result = x.copy()
    result[:, i] = y[i]
    return result


def ratio(x, i):
    return 1. + (y[i]-x[:, i])/slack(x, i)


def cost(x):
    value = np.ones(len(x))
    for i in range(n):
        value *= ratio(x, i)
        x = move(x, i)
    return value


def check_front(x, i):
    """All adjacent swaps moving i to first place in a canonical path."""
    for j in range(i-1, -1, -1):
        z = x.copy()
        z[:, :j] = y[:j]
        z = z[(z[:, i] < y[i]) & (z[:, j] < y[j])]
        if not len(z):
            continue
        lhs = ratio(z, i)*ratio(move(z, i), j)
        rhs = ratio(z, j)*ratio(move(z, j), i)
        stats['count'] += len(z)
        stats['defect'] = max(stats['defect'], np.max(np.abs(np.log(lhs/rhs))))


def check_tree(z, order):
    if not order:
        return
    i = order[0]
    lower = z.copy()
    lower[:, i] = lo[i]
    upper = move(z, i)
    check_front(z, i)
    check_front(lower, i)
    # The requested coordinate already equals y_i at the upper child.
    check_tree(lower, order[1:])
    check_tree(upper, order[1:])


def interpolate(x, ys):
    v = (x-lo)/(y-lo)
    result = np.zeros(len(x))
    for bits, f in zip(corners, ys):
        result += f*np.prod(np.where(bits, v, 1-v), axis=1)
    return result


def quadratic(x):
    # Coefficient of t^2 in P(tx), computed independently of the slack oracle.
    return sum(w*interpolate(t*x, values) for w, t in zip(weights, nodes))


def section_net(k):
    # The l-infinity unit sphere in sum(u)=0 is a hexagon.
    left = np.array([[1,-1,0], [1,0,-1], [0,1,-1],
                     [-1,1,0], [-1,0,1], [0,-1,1]], float)
    t = np.arange(k)/k
    return np.vstack([(1-t[:, None])*i+t[:, None]*j
                      for i, j in zip(left, np.roll(left, -1, axis=0))])


def samples(U):
    # Locate the m = 1e-5 level by radial bisection.
    # In this demonstration only, the oracle's interior flag is known explicitly.
    left = np.zeros(len(U))
    right = np.full(len(U), 3.)
    for _ in range(33):
        t = (left+right)/2
        x = a + t[:, None]*U
        u, v, w = x.T
        good = u*v+.5*(u+v)*w > 0.
        m = np.zeros(len(U))
        m[good] = np.minimum(slack(x[good], 0), slack(x[good], 1))
        left, right = np.where(m >= 1e-5, t, left), np.where(m >= 1e-5, right, t)
    return a + left[:, None]*U, left


if __name__ == '__main__':
    corners = np.array(list(product([0, 1], repeat=n)), bool)
    C = cost(a[None, :])[0]
    values = C/cost(np.where(corners, y, lo))
    B = .5*(quadratic((EYE[:, None]+EYE).reshape(-1,n)).reshape(n,n)
            - quadratic(EYE)[:, None] - quadratic(EYE)[None, :])
    assert abs(a@B@a-1.) < 1e-11
    assert np.max(np.abs(B-np.array([[0,.5,.25],[.5,0,.25],[.25,.25,0]]))) < 1e-11
    k = 1200
    U = section_net(k)
    X, lengths = samples(U)
    m = np.minimum(slack(X, 0), slack(X, 1))
    r = 1./sum(1./slack(a[None, :], i)[0] for i in range(n))
    mesh = .5/k
    R = 1./(np.min((1.-m)/lengths) - mesh/r)
    assert 0. < R < 2.01
    Z = np.vstack([t*X for t in nodes])
    assert np.all(Z < y)
    check_front(Z, 1)
    for flags in corners:
        selected = Z[np.all((Z < lo) == flags, axis=1)]
        if len(selected):
            order = list(np.where(flags)[0]) + list(np.where(~flags)[0])
            check_tree(selected, order)
    # Use a conservative illustrative defect ceiling for this floating point run.
    eps = 1e-8
    assert stats['defect'] < eps
    g = np.min(y[:2]-Z[:, :2])
    v = (Z-lo)/(y-lo)
    L = np.max(np.prod(np.abs(v)+np.abs(1-v), axis=1))
    mmax = m.max()
    eta = C*(np.exp(eps)*mmax/g*(np.abs(weights)@nodes)
             + n*(n-1)*eps*L*np.sum(np.abs(weights)))
    assert np.max(np.abs(quadratic(X))) <= eta
    distance = R*mmax + (R + R**2/r)*mesh
    err = eta + 2*(1.+R)*np.sum(np.abs(B))*distance
    assert 0 < err < .1
    margin = r*min(lo[0], nodes.min()*m.min()/2)
    print('synthetic 2+1 dimension square certificate')
    print('directions %d, interpolation targets %d, square evaluations %d'
          % (len(U), len(Z), stats['count']))
    print('observed log defect < 1e-8, ceiling used %.1e' % eps)
    print('quadratic matrix')
    for row in B:
        print(' '.join('%.6f' % (v if abs(v)>1e-11 else 0.) for v in row))
    print('inner radius %.6f, outer bound %.6f, mesh %.8f' % (r, R, mesh))
    print('minimum guaranteed probe margin %.6e' % margin)
    print('C %.6f, g %.6f, Lambda %.6f' % (C, g, L))
    print('sample error %.8f, edge displacement %.8f' % (eta, distance))
    print('boundary error %.8f' % err)
    print('section inclusions %.8f and %.8f' % (1/(1+err), 1/(1-err)))

    # A second way to extend finite values to the whole section, in coordinates
    # supplied by the recovered quadratic. Its center here is a.
    xy = np.column_stack(((X[:, 0]-X[:, 1])/2, X[:, 2]/2))
    assert np.max(abs(quadratic(X)-(1.-np.sum(xy**2, axis=1)))) < 1e-10
    angles = np.sort(np.arctan2(xy[:, 1],xy[:, 0]))
    max_gap = np.max(np.diff(np.r_[angles, angles[0]+2*np.pi]))
    chord = 2*np.sin(max_gap/4)
    direct = np.max(np.abs(quadratic(X))) + 1e-9
    assert direct < eta
    print('transformed chord mesh %.8f' % chord)
    for tag, e in [('squares',eta), ('direct',direct)]:
        low = np.sqrt(1.-e)*(1.-chord**2/2)
        high = np.sqrt(1.+e)
        c = (1.-mmax)*low/high
        d = 1.-.5*(chord+np.sqrt(2*(1.-c)))**2
        outer = high/((1.-mmax)*d)
        assert 0. < low < 1. < outer < 1.02
        print('%s sample error %.8f, actual section radii in [%.8f, %.8f]'
              % (tag, e, low, outer))


    # Separate exact example. Rational radial samples on a circle. Products
    # telescope algebraically, so no floating error budget enters this check.
    from fractions import Fraction as F
    from math import isqrt
    scale = 10**12

    def lower_sqrt(a):
        return F(isqrt(a.numerator*scale**2//a.denominator), scale)

    def upper_sqrt(a):
        return lower_sqrt(a) + F(1, scale)

    def down(a):
        return a.numerator*10**8//a.denominator

    def up(a):
        return -down(-a)

    steps = 1000
    lam = F(1, 10**6)
    mm = 2*lam
    gap = F(1,steps)
    for j in range(steps):
        h = F(j, steps)
        a1, a2 = (1-h*h)/(1+h*h), 2*h/(1+h*h)
        for _ in range(4):
            p1, p2 = (1-lam)*a1, (1-lam)*a2
            x1, x2, x3 = 1+p1-p2, 1-p1-p2, 2*p2
            q = x1*x2 + (x1+x2)*x3/2
            assert q == lam*(2-lam)
            assert max(x1,x2) < F(5,2)
            assert x3 < 2
            assert lam <= q/(1+abs(p1)) <= mm
            a1, a2 = -a2, a1
    print('separate rational circle, 4000 points, margin >= 1/120000000')
    for tag, e in [('squares',F(32)*mm*23/F(3,2)),('direct',mm)]:
        low = lower_sqrt(1-e)*(1-gap*gap/2)
        high = upper_sqrt(1+e)
        h = (1-mm)*low/high
        d = 1-(gap+upper_sqrt(2*(1-h)))**2/2
        out = high/((1-mm)*d)
        assert 0 < low < 1 < out < F(1002,1000)
        print('rational %s, section radii times 10^8 in [%d, %d]' % (tag, down(low), up(out)))
