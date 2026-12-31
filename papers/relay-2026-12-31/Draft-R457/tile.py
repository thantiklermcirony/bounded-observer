"""R457 synthetic exact block construction. Python 3.11 and NumPy.

A probability profile is given by nonnegative integer counts. All allocations,
marginal checks and colour checks use integers. Small cases also use dense
amplitudes. All Hamiltonians are zero. No fit, sampling or energy constraint.
"""
import os
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key] = "1"

from itertools import product
from math import prod

import numpy as np


def allocate(weights, unit):
    # One input bin holds 'unit' integer ticks. Row y needs weights[y] ticks.
    n = len(weights)
    assert sum(weights) == n*unit
    left = [unit]*n
    pieces = []
    x = 0
    for y,w in enumerate(weights):
        if 0 < 2*w < unit:
            pieces.append((x,y,w))
            left[x] -= w
            x += 1
    assert min(left)*2 >= unit
    x = 0
    for y,w in enumerate(weights):
        if 2*w < unit:
            continue
        while w:
            h = min(w,left[x])
            assert h > 0
            pieces.append((x,y,h))
            left[x] -= h
            w -= h
            if not left[x]:
                x += 1
    assert x == n and not any(left)
    return pieces


def colour(pieces, n):
    # Greedy edge colouring. Track the first unused row colour so a large
    # row never needs a fresh scan from zero for each additional edge.
    bins = [set() for _ in range(n)]
    rows = [set() for _ in range(n)]
    first = [0]*n
    edges = []
    for x,y,h in pieces:
        c = first[y]
        while c in bins[x] or c in rows[y]:
            c += 1
        bins[x].add(c)
        rows[y].add(c)
        while first[y] in rows[y]:
            first[y] += 1
        edges.append((x,y,c,h))
    return edges, 1+max(c for x,y,c,h in edges)


def exact_checks(weights, unit, edges, K):
    n = len(weights)
    # Distinct (y,c) make the columns disjoint. Distinct (x,c) kill all
    # off-diagonal entries of the reduced output for a uniform input.
    assert len({(x,y) for x,y,c,h in edges}) == len(edges)
    assert len({(y,c) for x,y,c,h in edges}) == len(edges)
    assert len({(x,c) for x,y,c,h in edges}) == len(edges)
    incoming, outgoing = [0]*n, [0]*n
    bx, ry = [0]*n, [0]*n
    for x,y,c,h in edges:
        assert 0 <= c < K and h > 0
        incoming[x] += h
        outgoing[y] += h
        bx[x] += 1
        ry[y] += 1
    assert incoming == [unit]*n and outgoing == weights
    assert max(bx) <= 4
    assert all(v*unit <= 2*w+2*unit for v,w in zip(ry,weights))
    delta = max(max(bx),max(ry))
    assert delta <= K <= max(bx)+max(ry)-1 <= 2*delta-1
    assert max(weights) <= K*unit <= 2*max(weights)+5*unit
    return max(bx),max(ry)


def dense(weights, unit, edges, K):
    n = len(weights)
    V = np.zeros((n*K,n))
    for x,y,c,h in edges:
        V[y*K+c,x] = np.sqrt(h/unit)
    assert np.linalg.norm(V.T @ V-np.eye(n)) < 1e-11
    # Complete on all input states, placing the prescribed columns at |x,0>.
    Q,_ = np.linalg.qr(V,mode="complete")
    U = np.empty_like(Q)
    U[:,::K] = V
    U[:,np.arange(n*K)%K != 0] = Q[:,n:]
    assert np.linalg.norm(U.T @ U-np.eye(n*K)) < 1e-11
    # Feed I/n times the pure first colour and trace the complete colour space.
    launched = U[:,::K]
    joint = launched @ launched.T/n
    output = joint.reshape(n,K,n,K).trace(axis1=1,axis2=3)
    target = np.diag([w/(n*unit) for w in weights])
    assert np.linalg.norm(output-target) < 1e-12


def test(counts, b, small):
    n = len(counts)**b
    unit = sum(counts)**b
    weights = [n*prod(word) for word in product(counts,repeat=b)]
    edges,K = colour(allocate(weights,unit),n)
    bx,ry = exact_checks(weights,unit,edges,K)
    if small:
        dense(weights,unit,edges,K)
    rank = (max(weights)+unit-1)//unit
    profile = "/".join(map(str,counts))
    print(f"{profile:10s} {b:2} {n:6} {len(edges):7} {bx:4} {ry:6} {rank:7} {K:6}"
          f"   {'yes' if small else '-'}")


if __name__ == "__main__":
    print("Synthetic zero-energy blocks. Profile entries are relative integer counts.")
    print("Degrees are maxima. Lower = ceiling of largest row mass. K = colours used.")
    print("profile     b  words  pieces  bin    row   lower      K   dense")
    cases = [((1,1),3),((1,3),3),((1,3),4),((1,1,2),2),((1,2,2),2),((0,2,3),3),
             ((1,2,7),2),((0,0,1),2),((1,1,1),3)]
    for profile,b in cases:
        test(profile,b,True)
    for profile,b in [((1,3),14),((3,5,7),8),((0,2,3),8),((1,2,7),8)]:
        test(profile,b,False)
    print("All integer checks passed. Small dense unitary and partial trace checks passed.")
