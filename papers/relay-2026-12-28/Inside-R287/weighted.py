"""R287. Certified overlap bounds on finite windows by integer word counts.

Let P_X be the projection onto equal sums of words in each legal
record class on X, extended by identity on the other cells. A record
lists the first discoveries of new upper and lower extrema, in order,
and the end position. Here positions are relative to the start at zero.
A span greater than S is illegal. This file estimates

    || P_AB P_BC - P_ABC ||

including on globally illegal words. The three lengths a,b,c are
positive. No assumption of commutativity is made. The norm is the
largest singular value of the overlap after removing the common global
directions. In particular a value one is possible for too little
overlap. These are finite checks, not a uniform gap proof.

Integer compression
-------------------
The product of two records denotes the record of the concatenation.
It is well defined since only the subsequent record extensions can
enlarge the previous interval. The implementation keeps uncapped
global records even when the local projections kill wider classes.
Write N_X(t) for the number of words of local record t on X. Compute
these counts by extending by u,d,h,k, retaining multiplicity two at
zero. Removing illegal prefixes cannot remove a legal word.

An orthonormal basis for P_AB uses a uniform AB class and an arbitrary
literal C word. The analogous basis for P_BC has a literal A word.
Rows for literal C words of the same local record are identical in
the overlap, as are columns for literal A words of the same record.
If C or A alone is illegal the corresponding rows or columns vanish.
Thus compress equal rows and columns onto normalized sums without
changing any nonzero singular value. Row indices are (u,z) with u
the record on AB and z on C. Column indices are (x,v) on A and BC.
Group by the common global record t=u z=x v. The entries are

    D_ij / sqrt(d_i e_j)
    d_i = N_AB(u) N_C(z),       e_j = N_A(x) N_BC(v)
    D_ij = N_A(x) N_C(z) sum_{y: x y=u, y z=v} N_B(y).

For each legal t subtract sqrt(d_i e_j)/N_ABC(t). This is precisely
the rank-one overlap of the global uniform direction. For illegal t
subtract nothing. The rows and columns in illegal blocks can have
unmatched mass because one of the two local projections can vanish.
One exact obstruction is a connected component of the nonzero
bipartite count graph with all its row and column masses matched.
There the square roots of the row and column masses supply a singular
pair of value one. In an illegal block one such component suffices.
In a legal block two suffice since the global projection removes
only one direction. These cases are certified separately.

Certification
-------------
Each real entry after subtraction is rounded toward zero on the grid
1/Q by integer square roots, forming the integer matrix Y. If p is
the larger matrix dimension the operator error is at most p/Q by
Frobenius norm. To enclose ||Y|| let C be the smaller Gram matrix.
Numerical eigenvectors merely propose an integer change of basis V.
Verify strict diagonal dominance of G=V^T V with positive diagonal.
With H=V^T C V and off_i the absolute off-diagonal row sum,

    max_i H_ii/G_ii <= ||Y||^2
        <= max_i (H_ii+off_i(H))/(G_ii-off_i(G)).

The first bound uses individual columns and the second uses twice
the absolute product bounded by the sum of squares. All certifying
arithmetic after choosing V is integer. A Frobenius bound may skip
blocks already below a certified lower bound. The final decimal
intervals are rounded out. The direct literal-word SVD checks at
small sizes are an independent floating-point cross-check only.
"""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from math import isqrt, sqrt

import numpy as np


Q = 1 << 80
DEC = 10**10


@lru_cache(None)
def join(a, b):
    record, pos = a
    ext, end = b
    lo = -record.count('d')
    hi = len(record)+lo
    x = y = pos
    for step in ext:
        if step == 'u':
            y += 1
            if y > hi:
                hi = y
                record += step
        else:
            x -= 1
            if x < lo:
                lo = x
                record += step
    return record, pos+end


@lru_cache(None)
def counts(S, n):
    active = {('', 0): 1}
    for _ in range(n):
        later = Counter()
        for key, mass in active.items():
            later[key] += 2*mass
            for inc in (('u', 1), ('d', -1)):
                k = join(key, inc)
                if len(k[0]) <= S:
                    later[k] += mass
        active = later
    return active


def blocks(S, a, b, c):
    A, B, C, AB, BC, ABC = [counts(S, n)
                            for n in (a, b, c, a+b, b+c, a+b+c)]
    left, right, middle = (defaultdict(dict), defaultdict(dict), Counter())
    for u, z in product(AB, C):
        left[join(u, z)][u, z] = AB[u]*C[z]
    for x, v in product(A, BC):
        right[join(x, v)][x, v] = A[x]*BC[v]
    for y, mass in B.items():
        lr = [(x, join(x, y)) for x in A if join(x, y) in AB]
        rr = [(z, join(y, z)) for z in C if join(y, z) in BC]
        for (x, u), (z, v) in product(lr, rr):
            middle[u, z, x, v] += mass
    for t in sorted(left.keys() & right.keys()):
        legal = len(t[0]) <= S
        N = ABC[t] if legal else 1
        if legal:
            assert sum(left[t].values()) == sum(right[t].values()) == N
        Y = []
        sums = Counter()
        supports = []
        for (u, z), d in left[t].items():
            vals = []
            rowsum = 0
            links = set()
            for (x, v), e in right[t].items():
                D = A[x]*C[z]*middle[u, z, x, v]
                rowsum += D
                if D:
                    links.add((x, v))
                sums[x, v] += D
                num = D*N-(d*e if legal else 0)
                y = isqrt((Q*num)**2//(N*N*d*e))
                vals.append(y if num >= 0 else -y)
            assert rowsum == d if legal else rowsum <= d
            supports.append((links, rowsum == d))
            Y.append(vals)
        for j, e in right[t].items():
            assert sums[j] == e if legal else sums[j] <= e
        # Components among rows with at least one common column.
        components = []
        for links, matched in supports:
            if not links:
                continue
            keep = []
            for others, good in components:
                if others.isdisjoint(links):
                    keep.append((others, good))
                else:
                    links.update(others)
                    matched &= good
            components = keep+[(links, matched)]
        filled = sum(good and all(sums[j] == right[t][j] for j in links)
                     for links, good in components)
        yield legal, Y, filled > int(legal)


def enclose(Y, lower):
    """Certified endpoints in units of 1/Q, or None for a skipped block."""
    n = max(len(Y), len(Y[0]))
    if lower > n and sum(y*y for row in Y for y in row) <= (lower-n)**2:
        return None
    Z = np.asarray(Y, dtype=object)
    if len(Z) > Z.shape[1]:
        Z = Z.T
    C = Z@Z.T
    _, vec = np.linalg.eigh(C.astype(float)/float(Q*Q))
    V = np.asarray([[round(float(x)*(1 << 47)) for x in row] for row in vec],
                   dtype=object)
    G, H = V.T@V, V.T@C@V
    low, high = 0, 0
    for i in range(len(C)):
        den = 2*G[i, i]-sum(abs(x) for x in G[i])
        assert den > 0
        low = max(low, isqrt(H[i, i]//G[i, i]))
        high = max(high, 1+isqrt(sum(abs(x) for x in H[i])//den))
    return max(0, low-n), min(Q, high+n)


def angle(S, a, b, c):
    result = [[0, 0], [0, 0]]
    for legal, Y, unit in blocks(S, a, b, c):
        cur = result[int(not legal)]
        if unit:
            cur[:] = [Q, Q]
            continue
        bound = enclose(Y, cur[0])
        if bound is not None:
            cur[0], cur[1] = max(cur[0], bound[0]), max(cur[1], bound[1])
    return [(lo*DEC//Q, (hi*DEC+Q-1)//Q) for lo, hi in result]


def literal_key(word):
    low = high = pos = 0
    record = ''
    for x in word:
        pos += int(x == 'u')-int(x == 'd')
        if pos > high:
            high, record = pos, record+'u'
        if pos < low:
            low, record = pos, record+'d'
    return record, pos


def literal(S, a, b, c):
    # Leave the external word indices uncompressed and use no joins.
    raw = defaultdict(list)
    for letters in product('hkud', repeat=a+b+c):
        word = ''.join(letters)
        raw[literal_key(word)].append(word)
    result = [0., 0.]
    for t, words in raw.items():
        left, right, both = Counter(), Counter(), Counter()
        for w in words:
            u, z = literal_key(w[:a+b]), w[a+b:]
            x, v = w[:a], literal_key(w[a:])
            p, q = len(u[0]) <= S, len(v[0]) <= S
            if p:
                left[u, z] += 1
            if q:
                right[x, v] += 1
            if p and q:
                both[(u, z), (x, v)] += 1
        if not both:
            continue
        bad = len(t[0]) > S
        mat = np.array([[both[i, j]/sqrt(d*e) -
                         (0. if bad else sqrt(d*e)/len(words))
                         for j, e in right.items()] for i, d in left.items()])
        result[bad] = max(result[bad], np.linalg.norm(mat, 2))
    return result


def interval(pair):
    def decimal(n):
        return f'{n//DEC}.{n%DEC:010d}'
    return '['+decimal(pair[0])+', '+decimal(pair[1])+']'


def main():
    tests = 0
    for S in range(1, 4):
        for a, b, c in ((1, 1, 1), (1, 2, 1), (2, 1, 2), (1, 2, 2)):
            bounds = angle(S, a, b, c)
            for val, (lo, hi) in zip(literal(S, a, b, c), bounds):
                assert lo/DEC-1e-12 <= val <= hi/DEC+1e-12
            tests += 1
    print('Independent literal-word comparisons passed', tests)
    print('Equal lengths A=B=C=m. Certified bounds on the two sector maxima')
    print('S    m  classes      legal global records           illegal global records')
    for S in (1, 2, 3):
        for m in (2, 4, 8, 16, 32, 64, 128):
            good, bad = angle(S, m, m, m)
            assert max(good[1]-good[0], bad[1]-bad[0]) <= 2
            print(f'{S} {m:4d} {len(counts(S,3*m)):8d}   {interval(good)}   {interval(bad)}')


if __name__ == '__main__':
    main()
