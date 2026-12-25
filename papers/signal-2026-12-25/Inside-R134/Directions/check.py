"""Exact finite mirror identities and conditioning. Python 3.10+."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod


def add(*vecs):
    return tuple(map(sum, zip(*vecs)))


def scale(x, v):
    return tuple(x*t for t in v)


def axes(d):
    return [tuple(int(i == j) for j in range(d)) for i in range(d)]


def frame(d):
    basis = axes(d)
    return (basis + [add(i, scale(s, j))
                     for i, j in combinations(basis, 2) for s in (1, -1)]
            + [add(i, j, k) for i, j, k in combinations(basis, 3)])


def determinant(matrix):
    a = [[F(item) for item in row] for row in matrix]
    det = F(1)
    for j, row in enumerate(a):
        if not row[j]:
            k = next((i for i in range(j+1, len(a)) if a[i][j]), None)
            if k is None:
                return F(0)
            a[j], a[k] = a[k], a[j]
            row = a[j]
            det = -det
        det *= row[j]
        for z in a[j+1:]:
            if z[j]:
                factor = z[j]/row[j]
                for t in range(j, len(a)):
                    z[t] -= factor*row[t]
    return det


def test_rank():
    for d in range(1, 8):
        dirs = frame(d)
        cols = list(combinations_with_replacement(range(d), 3))
        assert len(cols) == len(dirs) == comb(d+2, 3)
        mat = [[u[i]*u[j]*u[k] for i, j, k in cols] for u in dirs]
        det = abs(determinant(mat))
        assert det == 2**comb(d, 2)
        print(f'd={d}: {len(dirs)} directions, |det|={det}')
    eta = F(1, 1000)
    rival = lambda x, y: x*x*y-x*y*y
    assert [rival(*u) for u in [(1,0), (0,1), (1,1), (1,1+eta)]] == [0,0,0,-eta*(1+eta)]


# Three coordinates are enough to check every translation identity.
e = axes(3)
origin = (0, 0, 0)
allowed = set(frame(3))


def compact(weights):
    return {key: value for key, value in weights.items() if value}


def mix(*terms):
    """Each argument is a coefficient, a translation, and a stencil."""
    out = defaultdict(F)
    for scalar, shift, stencil in terms:
        for (u, x), a in stencil.items():
            out[u, add(x, shift)] += scalar*a
    return compact(out)


def pure(u):
    if u in allowed:
        return {(u, origin): F(1)}
    assert scale(-1,u) in allowed
    # Delta_{-v}^3 = -T_v^{-3} Delta_v^3.
    return {(scale(-1,u), scale(3,u)): F(-1)}


def pair(i, j):
    # 12 Delta_i^2 Delta_j, collected by pure direction.
    v = add(i, j)
    w = add(i, scale(-1,j))
    a = [
        (3,scale(-1,j),pure(v)), (-1,origin,pure(v)),
        (-3,scale(3,j),pure(w)), (1,scale(4,j),pure(w)),
        (3,origin,pure(i)), (-1,j,pure(i)), (-3,scale(2,j),pure(i)), (1,scale(3,j),pure(i)),
        (1,origin,pure(j)), (1,j,pure(j)), (-3,scale(-1,j),pure(j)),
        (-6,i,pure(j)), (3,scale(2,i),pure(j))]
    return mix((F(1,12), origin, mix(*a)))


def triple(i,j,k):
    s = mix((1,origin,pure(add(i,j,k))), (-1,origin,pure(add(i,j))),
            (-1,scale(3,i),pure(add(j,k))), (1,scale(3,i),pure(j)),
            (-3,add(i,j),pair(i,k)), (-3,scale(2,add(i,j)),pair(k,i)))
    return mix((F(1,6),add(scale(-2,i),scale(-1,j)),s))


def expand(stencil):
    weights = defaultdict(F)
    for (u, x), a in stencil.items():
        for n, c in enumerate((-1,3,-3,1)):
            weights[add(x,scale(n,u))] += a*c
    return compact(weights)


def direct(steps):
    weights = defaultdict(int)
    for mask in product((0,1), repeat=3):
        x = add(*(scale(b,u) for b,u in zip(mask,steps)))
        weights[x] += (-1)**(3-sum(mask))
    return compact(weights)


def stencil_for(ids):
    if len(set(ids)) == 1:
        return pure(e[ids[0]])
    if len(set(ids)) == 2:
        i,j = sorted(set(ids), key=ids.count, reverse=True)
        return pair(e[i],e[j])
    return triple(*(e[i] for i in ids))


def test_stencils():
    limits = {1:F(1),2:F(5,2),3:F(19,6)}
    for ids in product(range(3), repeat=3):
        s = stencil_for(ids)
        assert expand(s) == direct([e[i] for i in ids])
        assert sum(map(abs,s.values())) <= limits[len(set(ids))]
        for (u,x) in s:
            assert u in allowed
            for t in range(4):
                for j,a in enumerate(add(x,scale(t,u))):
                    assert -3 <= a <= ids.count(j)+3
    print('All 27 ordered third differences verified, including orientation, weights and guard.')
    for ids in ((0,0,0),(0,0,1),(0,1,2)):
        st = stencil_for(ids)
        print(ids, 'stencil terms', len(st), 'absolute sum', sum(map(abs,st.values())))
    v = defaultdict(int)
    for r,c in ((2,1),(3,2),(4,1)):
        for t,w in ((2,1),(-2,-1),(1,-2),(-1,2)):
            v[r+t] += c*w
    assert compact(v)=={0:-1,2:3,4:-3,6:1}


def anchor_coeff(n):
    L = sum(n)
    c = {origin: (L-1)*(L-2)//2}
    for j,t in enumerate(n):
        c[e[j]] = t*(2-L)
        c[scale(2,e[j])] = comb(t,2)
    for i,j in combinations(range(3),2):
        c[add(e[i],e[j])] = n[i]*n[j]
    return compact(c)


def third_bound(n):
    same = sum(comb(t,3) for t in n)
    distinct = sum(prod(s) for s in combinations(n,3))
    pair_count = comb(sum(n),3)-same-distinct
    return same + F(5,2)*pair_count + F(19,6)*distinct


def test_grid():
    # For all 125 endpoints, verify the complete expansion as a functional
    # of an arbitrary table. No random sample or smoothness assumption.
    for n in product(range(5), repeat=3):
        L = sum(n)
        anchors = anchor_coeff(n)
        assert sum(map(abs,anchors.values())) == 1+2*L*max(0,L-2)
        data = defaultdict(F, anchors)
        word = [i for i,t in enumerate(n) for _ in range(t)]
        prefixes = [origin]
        for i in word:
            prefixes.append(add(prefixes[-1],e[i]))
        norm = F(0)
        for a,b,c in combinations(range(L),3):
            st = stencil_for([word[a],word[b],word[c]])
            norm += sum(map(abs,st.values()))
            for p,v in expand(st).items():
                data[add(prefixes[a],p)] += v
        assert compact(data)=={n:1}
        assert norm<=third_bound(n)
    print('Exact expansion checked for 125 grid endpoints, with arbitrary table entries.')
    print('At (2,2,2): mirror multiplier on D',third_bound((2,2,2)),
          'anchor multiplier',sum(map(abs,anchor_coeff((2,2,2)).values())))


def test_rival():
    k = lambda v: 1+sum(y*y for y in v)+F(1,8)*prod(v)
    gap = {}
    for u in frame(3):
        a,b,c,d = [k(scale(F(t,2),u)) for t in (-3,-1,1,3)]
        gap[u] = (d+3*b-a-3*c)/4
    assert compact(gap) == {(1,1,1):F(3,16)}
    print('Strictly convex rival. Axes and pairs all zero, missing triple gap',gap[(1,1,1)])


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled')
    test_rank()
    test_stencils()
    test_grid()
    test_rival()
