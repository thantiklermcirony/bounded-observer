"""Exact real dimensions from sign control on a connected one-particle sector.

Standard library only. Each matrix entry uses two independent integer
coordinates (real, imaginary). Rational rank equals real rank here since a
minor of an integer matrix vanishes over either field at the same time.
"""
from functools import lru_cache
from itertools import combinations
from math import gcd

if not __debug__:
    raise RuntimeError("Assertions required.")


class Span:
    """Keep integer echelon rows in pivot order and in order of discovery."""
    def __init__(self):
        self.rows = {}
        self.basis = []

    def add(self, vector):
        v = vector
        while True:
            p = next((i for i, x in enumerate(v) if x), None)
            if p is None:
                return
            if p not in self.rows:
                d = gcd(*v)*(1 if v[p] > 0 else -1)
                self.rows[p] = tuple(x//d for x in v)
                self.basis.append(self.rows[p])
                return
            r = self.rows[p]
            d = gcd(v[p], r[p])
            a, b = r[p]//d, v[p]//d
            v = tuple(a*x-b*y for x, y in zip(v, r))


def mul(z, w):
    a, b = z
    c, d = w
    return a*c-b*d, a*d+b*c


def conj(z):
    return z[0], -z[1]


def skew_generator(h, upper):
    """K = -iH for real diagonal h and Gaussian integer upper entries."""
    n = len(h)
    K = [0]*(2*n*n)
    for i, x in enumerate(h):
        K[2*(n*i+i)+1] = -x
    for (i,j), (a,b) in upper.items():
        assert i < j and (a or b)
        u, v = 2*(n*i+j), 2*(n*j+i)
        K[u:u+2] = b, -a
        K[v:v+2] = -b, -a
    return tuple(K)


def real_after_gauge(n, K):
    """Try a diagonal phase change after discarding a scalar. Products of
    phases can be left unnormalized, since only reality is being tested.
    """
    def entry(i,j):
        u = 2*(n*i+j)
        return K[u:u+2]
    D = {0:(1,0)}
    todo = [0]
    while todo:
        i = todo.pop()
        for j in range(n):
            if j not in D and any(entry(i,j)):
                D[j] = mul(D[i], entry(i,j))
                todo.append(j)
    if len(D) != n:
        return None
    if any(entry(i,i) != entry(0,0) for i in range(n)):
        return False
    # All spanning-tree edges are real. Other choices preserving their
    # reality differ by one common phase and individual real signs.
    return all(mul(mul(D[i],entry(i,j)),conj(D[j]))[1] == 0
               for i,j in combinations(range(n),2))


@lru_cache(maxsize=1024)
def terms(n, A):
    return [(k//(2*n), (k//2)%n, k%2, a) for k,a in enumerate(A) if a]


def comm(n, A, B):
    """[A,B] by expanding elementary matrices i^p E_ab over real scalars."""
    C = [0]*(2*n*n)
    right = terms(n, B)
    for i,j,p,x in terms(n, A):
        for k,l,q,y in right:
            if j != k and l != i:
                continue
            z = -x*y if p == q == 1 else x*y
            if j == k:
                C[2*(i*n+l)+(p ^ q)] += z
            if l == i:
                C[2*(k*n+j)+(p ^ q)] -= z
    return tuple(C)


@lru_cache(maxsize=None)
def sign_mask(n, mask):
    return tuple((-1 if ((mask >> i) ^ (mask >> j)) & 1 else 1)
                 for i in range(n) for j in range(n) for _ in range(2))


def sign(n, A, mask):
    return tuple(x*y for x,y in zip(A,sign_mask(n,mask)))


def lie_dimension(n, K):
    # The multiple n*K - tr(K)*I has integer entries.
    trace_im = sum(K[2*(n*i+i)+1] for i in range(n))
    centered = [n*x for x in K]
    for i in range(n):
        centered[2*(n*i+i)+1] -= trace_im
    S = Span()
    # A simultaneous overall sign cancels in conjugation.
    for mask in range(1 << (n-1)):
        S.add(sign(n,centered,mask))
    j = 0
    while j < len(S.basis):
        for i in range(j):
            S.add(comm(n,S.basis[i],S.basis[j]))
        j += 1
    return len(S.basis)


def reachable_dimension(n, K):
    # Independent calculation on Hermitian operators. Keep the trace of P0.
    S = Span()
    S.add((1,)+(0,)*(2*n*n-1))
    j = 0
    while j < len(S.basis):
        x = S.basis[j]
        S.add(comm(n,K,x))
        for i in range(n):
            S.add(sign(n,x,1 << i))
        j += 1
    return len(S.basis)


def check(n, K, case):
    # Neither closure uses the gauge verdict or a predicted stopping rank.
    actual = lie_dimension(n,K), reachable_dimension(n,K)
    target = (n*(n-1)//2,n*(n+1)//2) if case else (n*n-1,n*n)
    assert actual == target, (n, K, actual, target)
    return actual


def gauge_example(i,j):
    # K_ij = u_i conjugate(u_j) times a real edge coefficient.
    z = mul((1,i+1), (1,-j-1))
    return -z[1], z[0]  # H_ij = i K_ij


def named(n):
    path = [(i,i+1) for i in range(n-1)]
    cycle = path+[(0,n-1)]
    all_pairs = list(combinations(range(n),2))
    complete = {(i,j):gauge_example(i,j) for i,j in all_pairs}
    changed = dict(complete)
    changed[0,1] = mul((0,1),changed[0,1])
    same = [3]*n
    tree = {e:(2,j+1) for j,e in enumerate(path)}
    cases = [
        ("real H path",same,{e:(1,0) for e in path},True),
        ("complex H path",same,tree,True),
        ("detuned complex H path",[4]+same[1:],tree,False),
        ("real H cycle",same,{e:(1,0) for e in cycle},n%2 == 0),
        ("imaginary hops on cycle",same,{e:(0,1) for e in cycle},True),
        ("phase gauged complete",same,complete,True),
        ("one rotated edge",same,changed,False),
    ]
    for label,h,upper,expected in cases:
        K = skew_generator(h,upper)
        case = real_after_gauge(n,K)
        assert case is expected
        dims = check(n,K,case)
        print(f"{n}  {label:26s} {str(case):5s} {dims[0]:3d} {dims[1]:3d}")


def supports(n):
    # One reproducible assignment per labelled support. Vary the scalar
    # part, phases, and whether the sites share one diagonal value.
    edges = list(combinations(range(n),2))
    counts = [0,0]
    for mask in range(1 << len(edges)):
        used = [e for j,e in enumerate(edges) if (mask >> j) & 1]
        mode = mask % 5
        h = [mask%3]*n
        if mode == 0:
            h[0] += 1
        def choose(i,j):
            if mode == 1:
                return gauge_example(i,j)
            if mode == 2:
                return (1+i+j,0)
            return ((1,0),(0,1),(1,1),(-1,2))[(n*i+j+mask)%4]
        K = skew_generator(h,{e:choose(*e) for e in used})
        case = real_after_gauge(n,K)
        if case is None:
            continue
        check(n,K,case)
        counts[int(case)] += 1
    assert sum(counts) == {3:4,4:38,5:728}[n]
    print(f"n={n}: {sum(counts)} supports, {counts[1]} real after gauge, {counts[0]} other.")


if __name__ == "__main__":
    print("Named examples. Columns: sites, Hamiltonian, real K after gauge and shift, Lie rank, P0 rank.")
    for size in (3,4,5):
        named(size)
    print("All connected labelled supports, one assignment per support.")
    for size in (3,4,5):
        supports(size)
    print("Exact integer elimination passed for both closures on every example.")
