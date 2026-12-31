"""Offline checks of compatibility of local word comparisons."""
from fractions import Fraction as F
from itertools import combinations, product
from math import sqrt

import numpy as np

TOL = 2e-9


def tree(letters, depth):
    return [''.join(s) for n in range(depth + 1)
            for s in product(letters, repeat=n)]


def check(words, gram, build=False):
    idx = {w: j for j, w in enumerate(words)}
    assert words[0] == '' and len(idx) == len(words)
    assert all(w[:-1] in idx for w in words)
    assert np.max(abs(gram-gram.T)) < TOL
    assert np.max(abs(np.diag(gram)-1)) < TOL
    edges = {}
    for letter in sorted({w[-1] for w in words[1:]}):
        out = [i for i, w in enumerate(words) if w.endswith(letter)]
        inp = [idx[words[i][:-1]] for i in out]
        assert np.max(abs(gram[np.ix_(inp, inp)]-gram[np.ix_(out, out)])) < TOL
        edges[letter] = (inp, out)
    vals, basis = np.linalg.eigh(gram)
    if vals[0] < -TOL:
        return False
    if build:
        # Orthogonal Procrustes extension on the positive eigenspace.
        keep = vals > 1e-11
        vectors = np.sqrt(vals[keep])[:, None] * basis[:, keep].T
        actions = {}
        for letter, (inp, out) in edges.items():
            x, y = vectors[:, inp], vectors[:, out]
            left, _, right = np.linalg.svd(y @ x.T)
            u = left @ right
            assert np.max(abs(u.T @ u - np.eye(len(u)))) < TOL
            assert np.max(abs(u @ x - y)) < TOL
            actions[letter] = u
        runs = {'': vectors[:, 0]}
        for w in words[1:]:
            runs[w] = actions[w[-1]] @ runs[w[:-1]]
        actual = np.stack([runs[w] for w in words])
        assert np.max(abs(actual @ actual.T - gram)) < TOL
    return True


def restrict(words, gram, subset):
    ids = [words.index(w) for w in subset]
    return gram[np.ix_(ids, ids)]


def smallest():
    words = ['', 'a', 'x', 'ax']
    cutoff = 1/sqrt(5)
    for t in (0., .2, cutoff, .5, .99, 1.):
        g = np.array([[1.,-t,t,t],[-t,1.,-t,-t],[t,-t,1.,-t],[t,-t,-t,1.]])
        for w in words[2:]:
            sub = words[:2]+[w]
            assert check(sub,restrict(words,g,sub),True)
        assert check(words,g,True) == (t <= cutoff)
        values = sorted([1+t, 1-t, 1+sqrt(5)*t, 1-sqrt(5)*t])
        assert np.max(abs(np.linalg.eigvalsh(g)-values)) < TOL
    print('Four-word boundary %.10f, probability distance at t=1 %.10f'
          % (cutoff,(1-cutoff)/2))


def two_readers():
    boundary = 1/sqrt(2)
    repairs = 0
    for depth in (1, 2, 3):
        common = tree('xyz', depth)
        a, b, m = 'x'*(depth+1), 'y'*(depth+1), 'z'*depth
        words = common + [a, b, a+'z', b+'z']
        pairs = [(a,m), (b,m), (a+'z',''), (b+'z','')]
        def table(t, signs, aligned=False):
            g = np.eye(len(words))
            def put(x, y, value):
                i, j = words.index(x), words.index(y)
                g[i,j] = g[j,i] = value
            for (u,v), sign in zip(pairs, signs):
                put(u, v, t*sign)
            if aligned:
                assert signs[0]*signs[1] == signs[2]*signs[3]
                put(a, b, signs[0]*signs[1])
                put(a+'z', b+'z', signs[2]*signs[3])
            return g
        for t in (0., .5, boundary, .8, 1.):
            signs = [1, 1, 1, -1]
            g = table(t, signs)
            for w in (a,b):
                sub = common+[w,w+'z']
                assert check(sub, restrict(words,g,sub), True)
            assert check(words, g, True) == (t <= boundary)
            for j in range(4):
                other = signs.copy()
                other[j] *= -1
                assert check(words, table(t,other,True), True)
                repairs += 1
            closest = table(min(boundary,t), signs)
            assert check(words, closest, True)
            assert abs(np.max(abs(closest-g))-max(0,t-boundary)) < TOL
        print('Two readers: depth %d, %d common words, all single-entry repairs pass'
              % (depth, len(common)))
    assert repairs == 60
    print('Joint boundary %.10f, distance at t=1 in probability %.10f' %
          (boundary, (1-boundary)/2))


def distance(k,t):
    if k*t*t <= 1:
        return 0.
    return (2*k*t + k-1 - sqrt((k-1)**2 + 4*k*(k-1)*t + 4*k))/(2*k)


def many_readers():
    common = tree('xy',3)
    for k in range(2,9):
        parents = common[-k:]
        children = [p+'x' for p in parents]
        words = common+children
        def table(t,delta):
            g = np.eye(len(words))
            for i,j in combinations(range(len(words)),2):
                if len(words[i]) == len(words[j]):
                    g[i,j] = g[j,i] = delta
            g[0,-k:] = g[-k:,0] = max(0,t-delta)
            return g
        t = .7 if k == 3 else 1/sqrt(k-1)
        g = table(t,0.)
        assert not check(words,g)
        # All maximal proper subcollections, hence all their restrictions.
        for w in children:
            sub = [u for u in words if u != w]
            assert check(sub,restrict(words,g,sub),True)
        delta = distance(k,t)
        assert abs(k*(t-delta)**2 - 1 - (k-1)*delta) < TOL
        assert not check(words,table(t,delta-1e-6))
        repaired = table(t,delta)
        assert check(words,repaired,True)
        for w in children:
            sub = common+[w]
            a,b = [restrict(words,x,sub) for x in (g,repaired)]
            assert abs(np.max(abs(a-b))-delta) < TOL
        print('k=%d, t=%.9f, all %d proper deletions pass, distance %.9f'
              % (k,t,k,delta))


def common_span():
    # Letter z acts on a calibrated invariant plane. The private branches
    # may carry any extra rotations of mutually perpendicular planes.
    def rotation(a):
        c,s = np.cos(a),np.sin(a)
        return np.array([[c,-s],[s,c]])
    def extension(angle):
        u = np.zeros((4,4))
        u[:2,:2], u[2:,2:] = rotation(np.pi/2),rotation(angle)
        return u
    common = ['', 'z', 'zz']
    xs = np.eye(4)[[0,1,0]].copy()
    xs[-1] *= -1
    vector_sets, words = [], common.copy()
    for i, letter in enumerate('abc'):
        u = extension(.2+i/5)
        branch = [letter+'z'*j for j in range(4)]
        words += branch
        v = np.array([.6,0.,.8,0.])
        private = np.stack([np.linalg.matrix_power(u,j) @ v for j in range(4)])
        vectors = np.vstack([xs,private])
        assert check(common+branch,vectors @ vectors.T,True)
        vector_sets.append(private)
    full = np.zeros((len(words),8))
    full[:3,:2] = xs[:,:2]
    for i, branch in enumerate(vector_sets):
        rows = slice(3+4*i,7+4*i)
        full[rows,:2] = branch[:,:2]
        full[rows,2+2*i:4+2*i] = branch[:,2:]
    assert check(words,full @ full.T,True)
    print('Invariant shared plane: three branches realized in one real space of rank %d'
          % np.linalg.matrix_rank(full))


def trials():
    lo, hi = F(1414213,10**6), F(1414214,10**6)
    assert lo**2 < 2 < hi**2
    assert ((2+hi)/4)**19 < F(1,20) < ((2+lo)/4)**18
    def tail(p):
        return p**33+33*(1-p)*p**32
    bound = tail((2+hi)/4+F(1,100))
    power = tail(F(99,100))
    assert bound < F(491,10000) and power > F(9569,10000)
    q = (2+sqrt(2))/4
    print('Ideal all-success probability under the null: 18 %.9f, 19 %.9f'
          % (q**18,q**19))
    print('One point allowance, 32 of 33: rounded risk bound %.9f, power bound %.9f'
          % (bound,power))


if __name__ == '__main__':
    smallest()
    two_readers()
    many_readers()
    common_span()
    trials()
