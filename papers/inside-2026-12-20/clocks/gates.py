"""Exact tests for the strip circuit. Python standard library only."""
from fractions import Fraction as Q
from random import Random


def dot(A, B):
    return [[sum(x*y for x, y in zip(row,col)) for col in zip(*B)] for row in A]


def transpose(A):
    return [list(c) for c in zip(*A)]


def eye(g):
    return [[int(i==j) for j in range(g)] for i in range(g)]


def step(rows, target, control, coefficient):
    rows[target] = [x+coefficient*y for x,y in zip(rows[target],rows[control])]


def crossing(q, p, labels, a, coefficients, backward):
    # Pass one block through the other. Every pair of opposite labels crosses once.
    g = len(labels)
    seen = set()
    depth = 0
    while True:
        pairs = [i for i in range(g-1)
                 if (labels[i]<a) == (not backward) and (labels[i+1]<a) == backward]
        if not pairs:
            break
        assert all(j-i >= 2 for i,j in zip(pairs,pairs[1:]))
        for i in pairs:
            t,c = (labels[i+1],labels[i]) if backward else (labels[i],labels[i+1])
            assert 0 <= t < a <= c < g and (t,c) not in seen
            seen.add((t,c))
            alpha = coefficients[t][c-a]*(-1 if backward else 1)
            step(q, i, i+1, alpha)
            step(p, i+1, i, -alpha)
            for row in (q,p,labels):
                row[i], row[i+1] = row[i+1], row[i]
        depth += 1
    assert len(seen) == a*(g-a) and depth == g-1
    return depth


def trial(a,b,rng):
    g = a+b
    U,Z = [[[Q(rng.randint(-7,7),rng.randint(1,11)) for _ in range(b)]
            for _ in range(a)] for _ in range(2)]
    q,p,labels = eye(g),eye(g),list(range(g))
    first = crossing(q,p,labels,a,U,False)
    second = crossing(q,p,labels,a,Z,True)
    assert labels == list(range(g)) and first+second == 2*(g-1)
    assert dot(q,transpose(p)) == eye(g)
    T = [x+y for x,y in zip(eye(a),U)]
    Qp = [[x-y for x,y in zip(row,product)]+z
          for row,product,z in zip(eye(a), dot(Z,transpose(U)),Z)]
    assert q[:a] == T and p[:a] == Qp
    P = dot(transpose(Qp),T)
    assert dot(P,P) == P
    assert P[-1][0] == Z[0][-1]
    assert P[0][-1] == U[0][-1]-dot(dot(U,transpose(Z)),U)[0][-1]
    # A reversible change of coordinates among retained outputs.
    H,G = eye(a),eye(a)
    if a>1:
        step(H,0,a-1,Q(2,3))
        step(G,a-1,0,-Q(2,3))
    assert dot(transpose(dot(G,Qp)),dot(H,T)) == P
    return bool(P[-1][0] or P[0][-1])


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    rng = Random(20407)
    results = [trial(a,g-a,rng) for g in range(2,13) for a in range(1,g) for _ in range(3)]
    print(len(results),"exact circuits checked.")
    print(sum(results),"with a nonzero endpoint witness.")
    print("At width 8 the construction uses",2*(8-1),"layers of disjoint adjacent pairs.")
