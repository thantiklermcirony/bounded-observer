"""R286. Reversible disposal of an obsolete block sum.

One contact uses the two paired output bits themselves as the record.
The mechanism needs no extra history tape, blank per-step flag or
charged delay. It uses the triplet promise on the continuing branch
and a reversible stopping label for its complement. Outgoing records
are material waste and must never be read again. The inverse below
certifies information accounting, not a backward step of the reader.

Contact alphabet
----------------
The ideal one-contact vector lies in the three local directions

    |0> = |00>,    |1> = (|01>+|10>)/sqrt(2),    |2> = |11>.

Send the orthogonal middle singlet to a terminal rejection label, leaving
the previous control and charge intact. Its outgoing material can be the
singlet itself. The label includes the first stopping time, so it cannot
collide with an already stopped computation. Off-code physical modes, if
present, also reject and pass through as raw material. They do not fit
in two paired bits. The two-bit claim concerns paired input and output.
After stopping, later releases can pass through unchanged. This uses
one stopping record for the entire trial. No singlet projection can be
implemented by measuring which of 01 and 10 was present.

The direct arm copies the triplet count k. The converted arm has levels
i=0,...,w with ideal relative squared weights R_i. For each total charge
q=i+k its input vector has components sqrt(m_k R_i), m=(1,2,1), omitting
the common phase and normalization. For desired changes Delta_i(k), the
target has components sqrt(m_k (R_i+Delta_i(k))). A real sector rotation
exists when the norms agree and target weights are nonnegative. Measure
neither arm. Both write the SAME outgoing record for each public count.
An output change of basis from the one middle ray to one orientation of
that charge has no effect on the conditional weight ratios.

Service rule
------------
With H=8 d^2 pre-step signs per main block, the old sum satisfies
|B|<=H d. Use the code b=2B for B>=0, b=-2B-1 otherwise. This costs
K=ceil(log2(2 H d+1)) bits and code zero represents zero. During service
the accumulated main profile must be independent of the obsolete sum.
In the block formula H A+(H-r)B this is true precisely at r=H. Hold A
and all completed main statistics fixed through the service.

If b>0 use beta>0 and let e_i=1 for 0<=i<w and zero otherwise.

    Delta_i(0) = beta e_(i-1)
    Delta_i(1) = -beta (e_(i-1)+e_i)/2
    Delta_i(2) = beta e_i.

At fixed total q the changes in squared norm are beta e_(q-1),
-beta(e_(q-2)+e_(q-1)), beta e_(q-2). Missing terms vanish.
An extreme public count therefore gains total w beta and a middle
count loses w beta. When b=0 use identity and no changes.

On count 0 or 2 emit 00 or 11 and keep b. On count 1 emit 01 for
even b and 10 for odd b, and replace b by floor(b/2). This rule
includes b=0. From the new b and the actual two emitted bits one
recovers k and old b exactly, hence whether the old rotation was
active. In particular 0 and 1 have different outgoing orientations.
Three integer counters for active outputs of each count suffice to
reconstruct the service contribution to R. They can be updated
modularly without wrap on reachable data and reversed after recovering
b. A running public position is updated in the same way. Thus within
the continuing subspace the discrete update is injective, and the
preceding controlled sector rotations remain isometric. Even if two
paths lead to the same current control, previously emitted distinguishable
records are never recombined. Only the direct and converted arms on the
same path interfere in the final comparison.

Use fixed service lengths J. At the boundary if b=0, swap that zero
register with the fresh equally encoded sum A, giving the next B and
clearing A. Otherwise retain both registers and park the main iteration
until terminal clearing. A first-park block index distinguishes these
branches. No service progress variable other than the scheduled clock
is required. The profile at parking still uses the completed A, and the
incomplete old sum is never needed. This describes service and the reset.
All other controller updates must separately be made reversible.

Cost of progress
----------------
Take d=2D+2, R=ceil(384 d/w) scheduled blocks, beta=1/(8(w+1)KR),
J=ceil(13/(w beta))+2K contacts per service. At most K active middle
counts occur per service. Over all services each level loses at most
beta K R=1/(8(w+1)), so a main-only lower bound above that amount
also makes all service rotations feasible, including the next debit.
If a service fails to clear, every contact in it was active. Its net
gain is at least w beta (J-2K)>=13. Earlier losses in total are at
most w/(8(w+1)). Thus either the register is clean or this service
alone pays the missing amplification, as long as the main profile
is nonnegative. The extra R J contacts are O((d/w)^2 log d), within
O(d^3/w) for w>=1. The control and service counters cost O(log d)
bits. The static gate description, precision and physical clock are
separate resources. This is no assertion of zero thermodynamic cost.
"""

from fractions import Fraction as F
from itertools import product
from math import ceil, sqrt


def encode(value):
    return 2*value if value >= 0 else -2*value-1


def decode(b):
    return b//2 if b % 2 == 0 else -(b+1)//2


def update(b, k):
    if k == 1:
        return b//2, 1 + b % 2
    return b, (0 if k == 0 else 3)


def recover(b, record):
    if record in (1, 2):
        return 2*b + (record-1), 1
    return b, (0 if record == 0 else 2)


def delta(i, k, w, beta):
    a, b = int(i > 0), int(i < w)
    return beta * (a, -F(a+b, 2), b)[k]


def sector(w, weights, beta, q):
    """Return orthogonal columns in charge q on the converted triplet."""
    labels = [(q-k, k) for k in range(3) if 0 <= q-k <= w]
    x = [(1, 2, 1)[k]*weights[i] for i, k in labels]
    y = [(1, 2, 1)[k]*(weights[i]+delta(i, k, w, beta)) for i, k in labels]
    assert sum(x) == sum(y) and min(y) >= 0
    v = [sqrt(a)+sqrt(b) for a, b in zip(x, y)]
    n = sum(t*t for t in v)
    mat = [[2*a*b/n-int(i == j) if beta else float(i == j)
            for j, b in enumerate(v)] for i, a in enumerate(v)]
    for row, target in zip(mat, y):
        assert abs(sum(z*sqrt(a) for z, a in zip(row, x))-sqrt(target)) < 2e-13
    return {key: {new: mat[i][j] for i, new in enumerate(labels)}
            for j, key in enumerate(labels)}


def gram_check(w, count):
    """All old codes simultaneously, with no hidden output history.

    A single incoming counter state is sufficient for the test. Additional
    counter values are translated bijectively given the recovered old b.
    The only output indices are the new code, route and level, two bits
    and a stopped tag. Input columns use the raw 00,01,10,11 basis.
    """
    weight = [F(i+3, 3*(w+1)) for i in range(w+1)]
    matrices = []
    for beta in (F(0), F(1, 40*(w+1))):
        m = {}
        for q in range(w+3):
            m.update(sector(w, weight, beta, q))
        matrices.append(m)
    cols = []
    for b, old, raw in product(range(count), range(-1, w+1), range(4)):
        # -1 is the distinct direct label at charge zero.
        k = raw.bit_count()
        u = matrices[int(b > 0)]
        column = u[old, k] if old >= 0 else {(-1, k): 1.0}
        out = {}
        for (level, new), x in column.items():
            code, rec = update(b, new)
            assert recover(code, rec) == (b, new)
            assert max(old, 0)+k == max(level, 0)+rec.bit_count()
            out[code, level, rec, False] = x/(sqrt(2) if k == 1 else 1)
        if k == 1:
            # The rejected component is left in the outgoing singlet.
            for rec in (1, 2):
                out[b, old, rec, True] = 0.5 if rec == raw else -0.5
        cols.append(out)
    for i, row in enumerate(cols):
        for j in range(i+1):
            overlap = sum(a*cols[j].get(key, 0.) for key, a in row.items())
            assert abs(overlap - int(i == j)) < 2e-13
    return len(cols)


def paths(bits, n):
    """Toy service windows, including padded idle steps and early zeros."""
    seen = set()
    failed = 0
    for b0, word in product(range(2**bits), product(range(3), repeat=n)):
        b = b0
        emitted = []
        totals = [0, 0, 0]
        for k in word:
            totals[k] += int(b > 0)
            b, y = update(b, k)
            emitted.append(y)
        end = (b, tuple(emitted))
        assert end not in seen
        seen.add(end)
        assert totals[1] <= bits
        if b:
            failed += 1
            assert sum(totals) == n
            assert totals[0]+totals[2]-totals[1] >= n-2*bits
        for letter, k in zip(reversed(emitted), reversed(word)):
            b, old = recover(b, letter)
            assert old == k
            totals[k] -= int(b > 0)
        assert b == b0 and totals == [0, 0, 0]
    return len(seen), failed


def costs(D, w):
    d = 2*D+2
    h = 8*d*d
    bits = (2*h*d).bit_length()
    blocks = (384*d+w-1)//w
    beta = F(1, 8*(w+1)*bits*blocks)
    service = ceil(13/(w*beta))+2*bits
    assert 2**(bits-1) < 2*h*d+1 <= 2**bits
    for j in (-h*d, -1, 0, 1, h*d):
        assert decode(encode(j)) == j and encode(j) < 2**bits
    assert w*beta*(service-2*bits) >= 13
    assert beta*bits*blocks == F(1, 8*(w+1))
    return bits, blocks, service, blocks*service


if __name__ == "__main__":
    columns = sum(gram_check(w, 9) for w in (1, 2, 4))
    print(f"{columns} raw input columns checked, including both routes and the singlet.")
    total, parked = paths(4, 7)
    print(f"{total} reversible toy services, {parked} parked with nonzero code.")
    for d0 in range(1, 65):
        for width in range(1, d0+1):
            costs(d0, width)
    print("Service schedule only, integer bounds checked for 1 <= w <= D <= 64.")
    print(" D  w   K  blocks  length per service  total contacts in services")
    for d0, width in ((1, 1), (4, 1), (4, 4), (16, 1), (16, 16), (64, 64)):
        print(f"{d0:2} {width:2} " + "{:3} {:7} {:19} {:27}".format(*costs(d0, width)))
