"""A non-Bravais weight comparison. Standard library, exact rational arithmetic."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import factorial, prod, log


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def metric(a,b):
    return 5*dot(a,b)-sum(a)*sum(b)


def norm(a):
    return metric(a,a)


def determinant(a):
    if not a:
        return 1
    return sum((-1)**j*v*determinant([r[:j]+r[j+1:] for r in a[1:]])
               for j,v in enumerate(a[0]))


def check_simple(poly):
    assert len(poly) > 0
    edges = defaultdict(list)
    for y,s in poly.items():
        assert len(s) == 4
        for a in s:
            edges[s-{a}].append(y)
    assert all(len(pair) == 2 for pair in edges.values())
    return edges


def cut(poly, u):
    gaps = {y:norm(u)-2*dot(y,u) for y in poly}
    assert all(gaps.values())  # no old vertex on the cutting plane
    if min(gaps.values()) > 0:
        return poly
    new = {y:s for y,s in poly.items() if gaps[y] > 0}
    for s,(y,z) in check_simple(poly).items():
        if gaps[y]*gaps[z] < 0:
            t = Q(gaps[y], gaps[y]-gaps[z])
            w = tuple(a+t*(b-a) for a,b in zip(y,z))
            assert w not in new
            new[w] = s | {u}
    check_simple(new)
    return new


def audit(poly, directions):
    check_simple(poly)
    for y,active in poly.items():
        assert determinant(list(active)) != 0
        for u in directions:
            f = norm(u)-2*dot(y,u)
            assert f >= 0 and (f == 0) == (u in active)
    counts = []
    products = []
    for k in range(1,5):
        faces = {frozenset(x) for s in poly.values() for x in combinations(s,k)}
        counts.append(len(faces))
        volumes = []
        for face in faces:
            d = determinant([[64*metric(v,w) for w in face] for v in face])
            assert d > 0
            volumes.append(Q(d, factorial(k)**2))
        products.append(prod(volumes))
    return counts, products


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    # Work in unscaled dual coordinates, applying physical scale 8 in volumes.
    base = {tuple(s*v for v in x) for x in product([0,1],repeat=4)
            if any(x) for s in (1,-1)}
    poly = {y:frozenset(u for u in base if 2*dot(u,y)==norm(u))
            for y in permutations(range(-2,3),4)}
    assert len(poly) == 120
    assert all(Q(dot(y,y)+sum(y)**2,5)==2 for y in poly)
    left,X = audit(poly,base)
    assert left == [30,150,240,120]
    shift = tuple(Q(j,17) for j in (1,2,3,5))
    candidates = {tuple(q+z for q,z in zip(shift,h))
                  for h in product([-2,-1,0,1],repeat=4)}
    candidates = {u for u in candidates if norm(u) <= 8}
    assert len(candidates) == 31
    assert min(norm(u) for u in candidates) == Q(74,289)
    assert 64*Q(74,289)>8
    for u in sorted(candidates, key=lambda v:(norm(v),v)):
        poly = cut(poly,u)
    right,Y = audit(poly,base|candidates)
    assert len(poly) == 160 and right == [38,198,320,160]
    assert len(set().union(*poly.values()) & base) == 22
    def census(counts,n):
        vals = [Q(c*n,j+2) for j,c in enumerate(counts)]
        assert all(x.denominator == 1 for x in vals)
        return tuple(int(x) for x in vals)
    f,g = census(left,1),census(right,2)
    assert f == (15,50,60,24) and g == (38,132,160,64)
    assert g[0]-f[0]-15 == 8
    print('Additional bisectors checked:',len(candidates))
    print('Left and right cell vertices: 120 and',len(poly))
    print('Incident face counts:',left,right)
    print('Face orbits per starting period:', f, g)
    print('Price residual per starting period: 8 times the edge price')
    print('On the 3^4 cover, equilibrium port masses: 1/81 and 1/162')
    # Display only. The positive rationals r below specify each logarithm exactly.
    for k,(x,y) in enumerate(zip(X,Y),start=1):
        r = Q(y*y,x)
        a = (log(r.numerator)-log(r.denominator))/(2*(k+1))
        print('Log volume contrast per original period, k =',k,'%.6f' % a)


if __name__ == '__main__':
    main()
