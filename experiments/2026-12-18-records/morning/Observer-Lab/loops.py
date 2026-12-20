"""Compare closed routes using order thresholds. Python 3.9+, standard library.
Run normally. Add --matrix to exercise complex matrix examples with NumPy.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from random import Random
from sys import argv


def compare(steps):
    """Each pair contains an outgoing slope and its reverse."""
    a, b = zip(*steps)
    return sorted([prod(a),prod(b)])


def rank_floor(small, large):
    """Smallest integer d compatible with the orbit inequality.
    Fractions give exact comparisons with no logs or tolerances.
    """
    if small == large == 1:
        return 1
    if not 1 < small <= large:
        raise ValueError("Incompatible with a nontrivial loop of this type")
    d, power = 2, small
    while power < large:
        power *= small
        d += 1
    return d


def edge(x,y):
    return max(F(a,b) for a,b in zip(x,y))


def route(xs):
    return [(edge(x,y), edge(y,x)) for x,y in zip(xs, xs[1:]+xs[:1])]


def exact():
    rng = Random(1812)
    print("Nested records, twice the weight on one more slot per step")
    for r in range(2,9):
        for u in (F(2),F(1001,1000)):
            xs = [[u if j < i else F(1) for j in range(r)] for i in range(r)]
            s,t = compare(route(xs))
            assert s == u and t == u**(r-1) and rank_floor(s,t)==r
            if u == 2:
                print(f"rank {r}, products {s} and {t}, inferred minimum {rank_floor(s,t)}")
            for i,j in combinations(range(r),2):
                assert edge(xs[i],xs[j])*edge(xs[j],xs[i]) == u
            scales = [F(rng.randint(1,20),rng.randint(1,20)) for _ in range(r)]
            ys = [[x*z for z in row] for x,row in zip(scales,xs)]
            assert compare(route(ys)) == [s,t]
            # Two copies of each coordinate are operationally invisible.
            assert compare(route([row+row for row in xs])) == [s,t]
    count = 0
    for r in (2,3,4):
        points = list(product((1,2), repeat=r))
        for m in (2,3,4):
            for xs in product(points, repeat=m):
                s,t = compare(route(xs))
                assert s >= 1 and t <= s**(min(r,m)-1)
                count += 1
    print("Exhaustive binary diagonal loops checked:", count)
    # A restricted family in a large cone can look perfectly reciprocal.
    xs = [(i,1,1,1,1,1) for i in (1,2,4,8)]
    assert compare(route(xs)) == [8,8]
    print("Restricted six-coordinate family, both loop products = 8")


def matrices():
    import numpy as np
    rng = np.random.default_rng(1701)
    def adj(x):
        return x.T.conj()
    def mat(r):
        return rng.normal(size=(r,r))+1j*rng.normal(size=(r,r))
    def threshold(x,y):
        # z is congruent to x, while the same map sends y to I.
        li = np.linalg.inv(np.linalg.cholesky(y))
        return np.linalg.eigvalsh(li@x@adj(li))[-1]
    def read(xs):
        return np.log(compare([(threshold(x,y),threshold(y,x))
                               for x,y in zip(xs, xs[1:]+xs[:1])]))
    # Reconstruct thresholds from loop weights W(a*Xa) over the matrix-unit
    # probe basis. The density matrix need not be a trace.
    def query(x,y,rho):
        r = len(x)
        basis = np.eye(r*r).reshape(r*r,r,r)
        def form(z):
            return np.array([[np.trace(rho@adj(a)@z@b) for b in basis] for a in basis])
        return threshold(form(x), form(y))
    n = probes = 0
    for r in range(2,8):
        identity = np.eye(r)
        h = mat(r)+3*identity
        ordered = [h@np.diag([2.]*i+[1.]*(r-i))@adj(h) for i in range(r)]
        s,t = read(ordered)
        assert np.allclose([s,t],np.log(2)*np.array([1,r-1]),atol=1e-9,rtol=0)
        for j in range(60):
            m = 3 + j%6
            xs = [z@adj(z)+identity for z in (mat(r) for _ in range(m))]
            s,t = read(xs)
            assert s > 0 and t <= (min(r,m)-1)*s + 1e-9
            if r==2:
                assert abs(t-s)<1e-9
            if j < 2:
                z = mat(r)
                rho = z@adj(z)+identity
                assert abs(query(xs[0],xs[1],rho)-threshold(xs[0],xs[1])) < 1e-8
                probes += 1
            n += 1
    print(f"Complex positive matrix loops checked: {n}. Weight reconstructions: {probes}.")
    print("All six transformed extremal examples attained the rank bound.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks.")
    exact()
    if "--matrix" in argv:
        matrices()
    print("All requested loop tests passed.")
