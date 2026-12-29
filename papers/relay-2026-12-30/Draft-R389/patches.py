"""R389. Exchange calibration with no common axis between stations. Python 3.11."""
from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter
from math import acos, cos, sqrt, sin, isclose

E = tuple(combinations(range(5), 2))
SIGNS = [(1,)*4 + s for s in product((1, -1), repeat=6)]
X = (2, 3, 5, 11, 19, 31, 47, 73, 101, 151)


def invertible(signs, rows):
    """A 5-row signed incidence matrix is nonsingular iff every component
    admits conflicting signs. Isolated vertices count as components."""
    adj = [[] for _ in range(5)]
    for e in rows:
        i,j = E[e]
        adj[i].append((j, signs[e]))
        adj[j].append((i, signs[e]))
    assigned = {}
    for a in range(5):
        if a in assigned:
            continue
        assigned[a] = 1
        stack = [a]
        conflict = False
        while stack:
            i = stack.pop()
            for j,s in adj[i]:
                if j not in assigned:
                    assigned[j] = assigned[i]*s
                    stack.append(j)
                elif assigned[j] != assigned[i]*s:
                    conflict = True
        if not conflict:
            return False
    return True


def determinant_certificate():
    masks = [sum(1 << e for e in r) for r in combinations(range(10),5)]
    family = []
    for signs in SIGNS:
        family.append({m for m in masks if invertible(signs,
                        [e for e in range(10) if (m >> e) & 1])})
    assert not family[0]
    # The complement of a five-edge set has exactly five edges.
    dual = [{1023 ^ m for m in t} for t in family]
    one = set()
    for e in range(10):
        flags = tuple(-1 if j == e else 1 for j in range(10))
        eps = (1,) + flags[:4]
        normalized = tuple(eps[i]*eps[j]*s for (i,j),s in zip(E,flags))
        one.add(SIGNS.index(normalized))
    assert len(one) == 10
    distinct, equal, exceptional = [], [], set()
    for i,j in product(range(1,64),repeat=2):
        n = len(family[i] & dual[j])
        if i != j:
            distinct.append(n)
        elif n:
            equal.append(n)
        else:
            exceptional.add(i)
    assert exceptional == one
    assert (len(distinct),min(distinct),len(equal)) == (3906,24,53)
    print("K5 complementary nonsingular row certificates")
    print("distinct nontrivial classes",len(distinct),"minimum ways",min(distinct))
    print("same nontrivial class",len(equal),"exceptions",len(exceptional))


def rref(A,n):
    A = [list(map(F,row)) for row in A]
    r, pivots = 0, []
    for i in range(n):
        j = next((j for j in range(r,len(A)) if A[j][i]),None)
        if j is None:
            continue
        A[r], A[j] = A[j], A[r]
        A[r] = [x/A[r][i] for x in A[r]]
        for k in range(len(A)):
            if k != r and A[k][i]:
                A[k] = [x-A[k][i]*y for x,y in zip(A[k],A[r])]
        pivots.append(i)
        r += 1
    return A,pivots


def null(A):
    n = len(A[0])
    R,pivots = rref(A,n)
    N = []
    for j in range(n):
        if j not in pivots:
            v = [F(0)]*n
            v[j] = F(1)
            for i,k in enumerate(pivots):
                v[k] = -R[i][j]
            assert all(sum(x*y for x,y in zip(row,v))==0 for row in A)
            N.append(v)
    return N


def local(flip=False,error=False):
    z = [dict() for _ in range(5)]
    for (i,j),x in zip(E,X):
        z[i][j] = z[j][i] = x
    if flip:
        z[1][2] *= -1
    if error:
        z[0][2] += 1
    return z


def normalized(z):
    return [{j:F(v-min(r.values()),max(r.values())-min(r.values()))
             for j,v in r.items()} for r in z]


def matrix(y,signs):
    rows = []
    for (i,j),s in zip(E,signs):
        r = [F(0)]*10
        r[2*i:2*i+2] = [y[i][j],1]
        r[2*j:2*j+2] = [-s*y[j][i],-s]
        rows.append(r)
    return rows


def bound(A):
    # The extra columns retain a left inverse after rational elimination.
    m,n = len(A),len(A[0])
    B,pivots = rref([r+[int(i==j) for j in range(m)]
                     for i,r in enumerate(A)], n)
    assert len(pivots) == n
    return max(sum(abs(x) for x in r[n:]) for r in B[:n])


def charts(flip,error):
    z = local(flip,error)
    y = normalized(z)
    sizes, ratios, bounds = Counter(), set(), []
    for signs in SIGNS:
        A = matrix(y,signs)
        N = null(A)
        if all(any(v[2*i] for v in N) for i in range(5)):
            sizes[len(N)] += 1
            v = next(v for v in N if v[0])
            # Slope projection has rank one, so this examines every admissible solution.
            assert all(v[2*i]*w[0] == v[0]*w[2*i] for w in N for i in range(5))
            ratios.add(tuple(abs(v[2*i]/v[0]) for i in range(5)))
        if flip and error:
            if signs == SIGNS[0]:
                A = [r[:1]+r[2:] for r in A]
            bounds.append(bound(A))
    if not error:
        spans = [max(r.values())-min(r.values()) for r in z]
        assert ratios == {tuple(F(x,spans[0]) for x in spans)}
        assert sizes == ({1:1} if flip else {2:1,1:10})
        print("flipped",flip,"spans",spans,"admissible sign classes",sum(sizes.values()))
    elif flip:
        assert not sizes and len(bounds)==64
        print("corrupted unbalanced chart rejected in all 64 classes")
        print("uniform normalized-entry rejection radius",F(1,2)/max(bounds))
    else:
        assert sizes == {1:1}
        print("corrupted balanced chart has a surviving class (reason to test sign freedom)")


def four():
    # Use the first six values in X for K4, in K4 lexicographic edge order.
    e = tuple(combinations(range(4),2))
    a,b = [35,7,F(7,2),1],[-202,-146,F(-215,2),-32]
    A = []
    for (i,j),x in zip(e,X):
        p = a[i]*x+b[i]
        q = a[j]*x+b[j]
        s = -1 if (i,j)==(2,3) else 1
        assert p == s*q and p != 0
        r = [0]*8
        r[2*i:2*i+2] = [x,1]
        r[2*j:2*j+2] = [-s*x,-s]
        A.append(r)
    N = null(A)
    assert len(N)==2
    assert any(v[0]*w[2]!=v[2]*w[0] for v,w in product(N,repeat=2))
    # Fit both models to a common short-delay branch by using a different
    # duration at each station.
    for i in range(4):
        for j,k in combinations([x for (u,v),x in zip(e,X) if i in (u,v)],2):
            for t in [0.001,0.002,0.003,0.004]:
                assert max(abs(a[i]*j+b[i]),abs(a[i]*k+b[i]))*t/a[i]<0.7
                assert isclose(cos((j-k)*t)**2,
                               cos(((a[i]*j+b[i])-(a[i]*k+b[i]))*t/a[i])**2)
    print("K4 signed ambiguity verified for all local pairs at four delays")


def records():
    # Local displayed readings k=1,2,3,4 have unrelated delay maps at the sites.
    z = local(True)
    y = normalized(z)
    for i,r in enumerate(z):
        lo,hi = min(r.values()),max(r.values())
        for k in (1,2,3,4):
            t = (k+.1*(i+1)*k*k)/5000
            assert max(abs(v) for v in r.values())*t < .7
            def angle(x,y):
                return acos(sqrt(cos((x-y)*t)**2))
            span = angle(hi,lo)
            assert abs(span/(hi-lo)-t) < 1e-11
            for j,v in r.items():
                assert abs(angle(v,lo)/span-y[i][j]) < 1e-8
                for u in r.values():
                    assert abs(angle(v,u)-abs(angle(v,lo)-angle(u,lo))) < 1e-10
    print("20 nonlinear local delay readings and all relative charts recovered")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    determinant_certificate()
    four()
    for flip,error in product((False,True),repeat=2):
        charts(flip,error)
    records()
