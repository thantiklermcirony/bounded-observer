"""Exact local geometric reachability. Standard library only, no files written.

This follows the sign and index order in InsideKernel/Balls.lean, in
particular steps_tell_turns, face, ric, all, ein. Basis entries are integer.
The independent inverse is verified over fractions.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
import sys

I = tuple(range(4))
SP = I[1:]
SIG = (-1, 1, 1, 1)
PAIR = tuple(combinations_with_replacement(I, 2))
TRIPLE = tuple(combinations_with_replacement(I, 3))
ORIGIN = ()
LABELS = [(k, i, j) for k in I for i, j in PAIR]
# The four missing numbers are (e_0,0,j). Conservation determines these.
FREE = [key for key in LABELS if key[:2] != (0, 0)]


def plus(x, *a):
    """Nonnegative lattice points in multiset notation, (+e_i) appends i."""
    return tuple(sorted(x + a))


def minor_bareiss(matrix):
    """Determinant with exact integer division and row swaps."""
    n = len(matrix)
    a = [list(row) for row in matrix]
    assert all(len(row) == n and all(type(x) is int for x in row) for row in a)
    denominator, sign = 1, 1
    for j in range(n - 1):
        pivot = next((k for k in range(j, n) if a[k][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            sign = -sign
        p = a[j][j]
        for u in range(j + 1, n):
            for v in range(j + 1, n):
                q, r = divmod(a[u][v] * p - a[u][j] * a[j][v], denominator)
                assert r == 0
                a[u][v] = q
            a[u][j] = 0
        denominator = p
    return sign * a[-1][-1]


def release(h):
    """Return (G at the origin, G at the neighbours), raw Lean formulas.

    h[(x,a)] is the diagonal step aa at x. All other entries vanish.
    Scaled turns and Ricci use twice the actual value, to stay integral.
    """
    def H(x, a, c):
        return h.get((x, a), 0) if a == c else 0

    def q(x, a, b, c):
        return H(x,a,c)+H(plus(x,a),b,c)-H(plus(x,b),a,c)-H(x,b,c)

    @lru_cache(maxsize=None)
    def turn2(x, a, c, b):
        return -q(x,a,b,c)+q(x,a,c,b)-q(x,c,b,a)

    def face2(x, a, b, c, d):
        return (turn2(x,a,c,d)+turn2(plus(x,a),b,c,d)
                -turn2(plus(x,b),a,c,d)-turn2(x,b,c,d))

    def ein(x):
        ric2 = {(b,d):sum(SIG[a]*face2(x,a,b,a,d) for a in I)
                for b in I for d in I}
        tr2 = sum(SIG[b]*ric2[b,b] for b in I)
        assert all(ric2[b,d] == ric2[d,b] for b,d in PAIR)
        table = {}
        for i,j in PAIR:
            num = 2*ric2[i,j] - (SIG[i]*tr2 if i == j else 0)
            val = Q(num,4)
            table[i,j] = val.numerator if val.denominator == 1 else val
        return table

    centre = ein(ORIGIN)
    out = {}
    for k in I:
        vals = ein((k,))
        for i,j in PAIR:
            out[k,i,j] = vals[i,j]
    assert balanced(centre, out)
    return centre,out


def entry(T, k, i, j):
    return T[k,min(i,j),max(i,j)]


def balanced(C, T):
    return all(sum(SIG[a]*(entry(T,a,a,j)-C[min(a,j),max(a,j)]) for a in I) == 0
               for j in I)


def extend(C, free):
    T = {k:free.get(k,0) for k in FREE}
    for j in I:
        T[0,0,j] = (C[0,j] + sum(entry(T,a,a,j)-C[min(a,j),max(a,j)] for a in SP))
    assert balanced(C,T)
    return T


def spare(*indices):
    return min(set(SP)-set(indices))


def N(h, i, j, x):
    return sum(h.get((x,a),0) for a in SP if a != i and a != j)


def reduced(h, x, i, j):
    """Independent diagonal-step formula, including nonzero-centre tests."""
    def delta2(a,b,k,l):
        return (N(h,k,l,plus(x,a,b))-N(h,k,l,plus(x,a))
                -N(h,k,l,plus(x,b))+N(h,k,l,x))
    if i != j:
        return -delta2(i,j,i,j)
    return SIG[i]*sum(SIG[k]*delta2(k,k,k,i) for k in I if k != i)


def finish_diagonal(h, point, goal):
    # point is () or (d,). Only input shell len(point)+2 is being used.
    r = {i:sum(N(h,k,i,plus(point,k,k)) for k in SP if k != i)-goal[i,i]
         for i in SP}
    total = Q(sum(r.values()), 2)
    for i in SP:
        h[plus(point,0,0),i] = total - r[i]


def shell_two(C):
    """Exactly 10 coefficients set the centre, leaving neighbours adjustable."""
    h = {(x,spare(*x)):-C[x] for x in combinations(I,2)}
    h[(1,1),2] = -C[0,0]
    finish_diagonal(h,ORIGIN,C)
    return h


def shell_three(T):
    """Exactly 36 coefficients set the balanced neighbours, keeping centre zero."""
    h = {}
    for p in combinations(I,3):
        m, = set(I)-set(p)
        v = {k:-T[(k,)+tuple(i for i in p if i != k)] for k in p}
        for b in SP:
            h[p,b] = v[b]-v.get(0,0) if b in p else v[0]
    for d in I:
        for k in SP:
            if k != d:
                h[plus((d,),k,k),spare(d,k)] = -entry(T,k,k,d)
        if d != 0:
            h[(d,d,d),spare(d)] = -T[d,0,0] + sum(entry(T,k,k,d) for k in SP if k != d)
        finish_diagonal(h,(d,),{(i,i):T[d,i,i] for i in SP})
    return h


def solve(C,T):
    """Right inverse for any five symmetric rational tables obeying the four signs."""
    if not balanced(C,T):
        raise ValueError("Unbalanced target")
    low = shell_two(C)
    _, initial = release(low)
    high = shell_three({key:T[key]-initial[key] for key in LABELS})
    return {**low,**high}


def main():
    if not __debug__:
        raise SystemExit("Use Python with assertions enabled.")
    zero = dict.fromkeys(PAIR,0)
    low = sorted(shell_two(zero))
    high = sorted(shell_three(extend(zero,{})))
    assert len(low) == 10 and len(high) == len(FREE) == 36
    # Independently evaluate all 90 two- or three-step diagonal basis fields.
    mats = {}
    for site in PAIR+TRIPLE:
        for axis in SP:
            h = {(site,axis):1}
            C,T = release(h)
            assert C == {(i,j):reduced(h,(),i,j) for i,j in PAIR}
            assert T == {(k,i,j):reduced(h,(k,),i,j) for k,i,j in LABELS}
            if len(site)==3:
                assert C == zero
            mats[site,axis] = [C[k] for k in PAIR]+[T[k] for k in FREE]
    det2 = minor_bareiss([mats[s][:10] for s in low])
    det3 = minor_bareiss([mats[s][10:] for s in high])
    detall = minor_bareiss([mats[s] for s in low+high])
    assert (abs(det2),abs(det3),abs(detall)) == (2,16,32)
    print("Signed weights:",SIG)
    print("Independent reduced formula matches all 90 basis inputs.")
    print("Centre determinant, neighbour determinant, combined determinant:",det2,det3,detall)
    print("Zero centre: 36 free numbers on 20 sites. Witness columns site:axis")
    print(" ".join("".join(map(str,s))+":"+str(i) for s,i in high))
    # Test the constructive right inverse using all 46 independent output vectors.
    columns = []
    for label in list(PAIR)+FREE:
        C = {k:int(k == label) for k in PAIR}
        T = extend(C,{label:1})
        solution = solve(C,T)
        assert release(solution) == (C,T)
        assert set(solution)==set(low+high)
        assert all(Q(2*x).denominator==1 for x in solution.values())
        columns.append(solution)
    norm = max(sum(abs(c[k]) for c in columns[10:]) for k in high)
    print("All 46 target basis vectors reconstructed with half-integer coefficients.")
    print("Right inverse infinity norm on the 36 free neighbour inputs:",norm)
    invalid = extend(zero,{})
    invalid[0,0,2] = 1
    try:
        solve(zero,invalid)
    except ValueError:
        print("Rejected a single unbalanced entry.")
    else:
        raise AssertionError("Spill test failed.")

if __name__ == "__main__":
    main()
