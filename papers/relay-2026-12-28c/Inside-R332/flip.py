"""R332. Exact edge replacements and energies, floating-point phase readout.
Run with Python 3.11 or later, standard library only. Synthetic parameters.
"""
from cmath import exp, phase
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import asin, ceil, isclose, log, sqrt

N = 10
V = range(N*N)
BETA = F(17, 50)


def point(i, j):
    return (i % N)*N + j % N


def edge(x, y):
    return frozenset((point(*x), point(*y)))


def torus():
    faces = set()
    for i, j in product(range(N), repeat=2):
        p, a, b, c = [point(i+x, j+y) for x, y in ((0,0),(1,0),(0,1),(1,1))]
        faces.update((frozenset((p,a,c)), frozenset((p,b,c))))
    return faces


def mesh(faces):
    counts = Counter(frozenset(e) for f in faces for e in combinations(f,2))
    assert len(faces) == 2*len(V) and len(counts) == 3*len(V)
    assert set(counts.values()) == {2}
    d = Counter(i for e in counts for i in e)
    q = tuple(6-d[i] for i in V)
    assert sum(q) == 0
    return set(counts), q


def flip(faces, e):
    old = {f for f in faces if e <= f}
    assert len(old) == 2
    opposite = frozenset().union(*old) - e
    assert len(opposite) == 2 and not any(opposite <= f for f in faces)
    return (faces - old) | {opposite | {i} for i in e}


def settings(changes, base=None):
    if base is None:
        base = START
    for bits in product((0,1), repeat=len(changes)):
        variants = []
        for order in permutations([e for bit, e in zip(bits,changes) if bit]):
            faces = base
            for e in order:
                faces = flip(faces,e)
            variants.append(faces)
        assert all(v == variants[0] for v in variants)
        yield bits, mesh(variants[0])


def mixed(table):
    return sum((-1)**bits.count(0) * val for bits,val in table.items())


def support(e):
    return {i for i,q in enumerate(mesh(flip(START,e))[1]) if q}


def distance(a,b):
    seen = set(a)
    for length in V:
        if seen & b:
            return length
        seen |= {v for e in EDGES if e & seen for v in e}
    raise AssertionError("disconnected")


def quadratic(q):
    return q*q


def hidden(q):
    return q*q*(q*q-1)*(q*q-4)


def nuisance(bits,edges,qs):
    cost = F(37,11) + sum(F((k+7)*bit, 3+k) for k,bit in enumerate(bits))
    cost += sum(F((i*i+11*i+1)%19-8,7)*q for i,q in enumerate(qs))
    cost += F(sum((13*min(e)+17*max(e))%23 for e in edges),97)
    return cost


def read(table,t=1):
    # Prepare the first bit in |+>, keeping the second bit fixed.
    z = []
    for b in (0,1):
        # Common 1/sqrt(2) amplitude normalization goes into the means.
        p, q = (exp(-1j*t*float(table[a,b])) for a in (0,1))
        px = abs(p+q)**2/4
        py = abs(p-1j*q)**2/4
        z.append(complex(2*px-1,2*py-1))
    return phase(z[0]*z[1].conjugate())/t


def pair(name, A, B, sign):
    data = dict(settings((A,B)))
    a,b = support(A),support(B)
    if sign:
        assert a & b == {0}
    else:
        assert distance(a,b) == 4
    assert all(data[1,1][1][i] == data[1,0][1][i]+data[0,1][1][i] for i in V)
    for e in set.union(*(edges for edges,_ in data.values())):
        assert mixed({bits:int(e in edges) for bits,(edges,_) in data.items()}) == 0
    for i in V:
        assert mixed({bits:qs[i] for bits,(_,qs) in data.items()}) == 0
        if i not in a & b:
            for j in (-2,-1,0,1,2):
                assert mixed({bits:int(qs[i] == j) for bits,(_,qs) in data.items()}) == 0
    Q = {k:sum(map(quadratic,qs)) for k,(_,qs) in data.items()}
    assert tuple(Q.values()) == (0,4,4,8+2*sign)
    assert all(hidden(q) == 0 for _,qs in data.values() for q in qs)
    offsets = {k:nuisance(k,*val) for k,val in data.items()}
    assert mixed(offsets) == 0
    for beta in (-BETA, F(0), BETA):
        energy = {k:offsets[k]+beta*Q[k] for k in data}
        assert mixed(energy) == 2*sign*beta
        observed = read(energy)
        assert isclose(observed, float(mixed(energy)), abs_tol=1e-11)
    cubic = mixed({k:sum(q**3 for q in qs) for k,(_,qs) in data.items()})
    assert cubic == {"++":6,"--":-6}.get(name,0)
    print("%-4s %2d  %2d  %+6.3f  %+2d" %
          (name, Q[1,1], mixed(Q), 0. if abs(observed)<1e-11 else observed, cubic))
    return data


def stencil(data):
    """Mixed response to every site-specific deficit indicator."""
    weights = Counter()
    for bits,(_,qs) in data.items():
        for i,q in enumerate(qs):
            weights[i,q] += (-1)**bits.count(0)
    assert all(i == 0 or weight == 0 for (i,_),weight in weights.items())
    return Counter({q:w for (i,q),w in weights.items() if i == 0 and w})


def second(q):
    return Counter({q-1:1, q:-2, q+1:1})


def reconstruct(data,triple):
    """The observed stencils span all second differences on deficits -6 to +3."""
    for key in ((0,1),(1,0)):
        assert stencil(data[key]) == Counter({q:-w for q,w in second(0).items()})
    assert stencil(data[0,0]) == second(1)
    assert stencil(data[1,1]) == second(-1)
    st = stencil(triple)
    st.update(second(1))
    assert st == second(2)
    rim = [(1,0),(1,1),(0,1),(-1,0),(-1,-1),(0,-1)]
    edges = [edge(rim[i],rim[(i+1)%6]) for i in range(6)]
    base = START
    for j in range(5):
        pairdata = dict(settings([edges[0],edges[3]],base))
        assert stencil(pairdata) == second(-1-j)
        if j < 4:
            base = flip(base,edges[(1,2,4,5)[j]])
    # Arbitrary values in this range, including higher powers and a cubic term.
    law = {q:F(q**6-7*q**3+19*q-3,17) for q in range(-6,4)}
    rec = {-6:F(0),-5:F(0)}
    for q in range(-5,3):
        slope_change = sum(w*law[s] for s,w in second(q).items())
        rec[q+1] = slope_change+2*rec[q]-rec[q-1]
    assert all(law[q]-rec[q] == law[-6]+(q+6)*(law[-5]-law[-6]) for q in law)
    print("Site stencils recover degrees 3 through 12 modulo an affine term.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    START = torus()
    EDGES, initial = mesh(START)
    assert set(initial) == {0}
    o = (0,0)
    left = [edge(o,(-1,-1)),edge((-1,0),(-1,-1))]
    right = [edge(o,(1,1)),edge((1,0),(1,1))]
    print("100 vertices, 300 edges, 200 triangles")
    print("pair Q11  DQ   phase   D(q^3)")
    data = {}
    for i,j in product((0,1),repeat=2):
        data[i,j] = pair("+-"[i]+"+-"[j], left[i],right[j],(-1)**(i+j))
    pair("far",left[0],edge((4,4),(5,5)),0)
    triple = dict(settings((left[0],edge(o,(1,0)),edge(o,(0,1)))))
    assert triple[1,1,1][1][0] == 3
    results = []
    for law in (quadratic,hidden):
        results.append(mixed({k:sum(map(law,qs)) for k,(_,qs) in triple.items()}))
    assert results == [0,360]
    print("Triple difference for Q and the hidden term", *results)
    reconstruct(data,triple)
    eps = 0.05
    n = ceil(2*log(2*20/0.01)/eps**2)
    print("Trials per mean",n,"total",20*n)
    print("Absolute beta error bound %.8f" % asin(sqrt(2)*eps))
    print("Synthetic checks passed for signed coefficients -0.34, 0 and +0.34.")
