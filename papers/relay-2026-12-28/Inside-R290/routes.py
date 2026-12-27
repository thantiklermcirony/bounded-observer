"""R290. Signed routing with full perfect matchings, including every sink.

Model and compression
---------------------
Each ordinary call is I or [[c,s],[-s,c]] with c=cos(chi), s=sin(chi).
An ordered matching puts its pairs on consecutive computational labels
by a permutation, calls on the low bit, then undoes the permutation.
Reusing precisely the same matching r times replaces chi by r chi.
This applies equally to unused labels and garbage. Nothing is discarded
between calls. The identity device leaves every amplitude unchanged.

One private middle label realizes each signed unit of A[j,i]. Launch
from data i to that label with positive sign, then collect at j with
the indicated sign. Finish all launches before any collection. While
live, every idle label is paired with a previously untouched blank for
the entire current slot. A launched middle goes live immediately after
its launch and retires immediately after collection. Old garbage never
interacts with live labels. Unused future blanks pair with each other,
so they still have zero amplitude at first use on every data input.

Every path from data back to data either stays put or takes precisely
one launch and its collection. The first contributes the product of
slot cosines. Divide by this product when nonzero. Each transfer then
contributes a signed product of the tangents of its two slots. For
single-call slots the compression is c^T (I + tan(chi)^2 A).

For monic p(y) of degree d vanishing at y=cot(chi)^2, use the negative
companion with superdiagonal -1 and last row the lower coefficients in
ascending order. The vector (1,y,...,y^(d-1)) has eigenvalue -y.
The known Q reader on 00 followed by heralding signal zero gives pointer
amplitudes (s^2,c^2). Preparing d-1 copies, keeping just the label
2^j-1 for each weight j by a flag, and relabelling gives exactly
the required vector after normalization. This whole herald precedes
the unknown device. Measure data versus its complement at the end.

Storage
-------
Let E be the sum of absolute entries, e_i the outgoing and f_j the
incoming degrees, T=max e + max f. Schedule each source as late and
each destination as early as possible in its own phase. This minimizes
the total idle time of middles for this two-phase plan, namely
sum binom(e_i,2) + sum binom(f_j,2). Idle data need d T - 2 E sinks.
Including data and middles, at most

    d(1+T) - E + sum binom(e_i,2) + sum binom(f_j,2) + T

labels suffice before rounding to a power of two. The last T pays for
one extra blank whenever old garbage is odd. The script precomputes
the exact count with that parity correction, then streams full
permutations. For large spaces it propagates the data basis and two
full-space test vectors, avoiding a dense square matrix. For small
spaces it propagates the full identity matrix as well.

Special case without any herald, reader or loaded angle
------------------------------------------------------
At chi=pi/15 one data label and three edges suffice. Launch each with
two calls, collect in order with five, three and one calls and signs
-, -, +. The data amplitude vanishes since

    tan(2 chi) (tan(5 chi) + tan(3 chi) - tan(chi)) = 1.

Below, an integer polynomial replay of every label proves the zero
simultaneously for every primitive k pi/15. Indeed Im((cot chi+i)^15)
factors into the analogous third and fifth powers times
y^4 - 28 y^3 + 134 y^2 - 92 y + 1. The lower powers do not vanish at
these angles. The reversed polynomial in tan(chi)^2 divides the final
unnormalized amplitude. The 15-call construction makes no optimality
claim. All its slots are fixed permutations of four bits.

Without Q, at least eleven calls are necessary here
---------------------------------------------------
Assume zero wires, basis permutations, ordinary calls, computational
measurements and classical feedback only. Freeze classical randomness
on a successful identity path. Follow that path, retaining any discarded
wires as inaccessible spectators, and take its final identity basis
amplitude. Replace each unknown by I+tJ, t=tan(chi), J=[[0,1],[-1,0]].
For T calls the amplitude p(t) has integer coefficients bounded in
modulus by binom(T,j) at degree j. Each choice of j uses of J gives a
signed basis path or zero. Thus p(0)=1, and p'(0)=0 since a single
off-path flip cannot rejoin the identity path by injective permutations
and coordinate projections. Also |p(t)| <= (1+t^2)^(T/2) for ALL real t
by contractivity after normalization.

An exact decision forces p(t)=0 at the target angle. The degree-eight
factor f(t)=1-28t^2+134t^4-92t^6+t^8 is minimal there. Indeed adjoining
i to Q(t) gives Q(i,exp(2i chi))=Q(zeta_60), of degree 16, and t is
real. If T<=10, the only possible form is f(t)(1+b t^2) for integer b.
Degree eight gives |1-92b| <= 45, hence b=0. But f(1/sqrt(2))=145/16
exceeds (3/2)^5, a contradiction. The bound assumes no Q reader
in preparation or at any later stage.
"""

from math import comb, cos, pi, sin, sqrt, tan

import numpy as np


def schedule(d, edges, repetitions=None):
    """An edge is (source, destination, sign). Each slot has disjoint data."""
    src = [[] for _ in range(d)]
    dst = [[] for _ in range(d)]
    for k, (i, j, sign) in enumerate(edges):
        assert 0 <= i < d and 0 <= j < d and sign in (-1, 1)
        src[i].append(k)
        dst[j].append(k)
    slots = []
    for groups, launch in ((src, True), (dst, False)):
        width = max(map(len, groups))
        for t in range(width):
            pos = t - width if launch else t
            active = [group[pos] for group in groups if -len(group) <= pos < len(group)]
            slots.append((launch, active))
    if repetitions is None:
        repetitions = [1] * len(slots)
    assert len(repetitions) == len(slots) and all(r > 0 for r in repetitions)

    used = live = d
    pads = 0
    for launch, active in slots:
        pad = (used - live) % 2
        pads += pad
        used += pad + live - (0 if launch else 2 * len(active))
        live += len(active) if launch else -len(active)
        assert used % 2 == 0 and d <= live <= used
    idle = sum(comb(len(g), 2) for g in src + dst)
    assert live == d and used == d * (1 + len(slots)) - len(edges) + idle + pads
    size = 1 << (used - 1).bit_length()
    assert size <= 2**17 and sum(repetitions) <= 600  # replay guard only
    return size, used, [(launch, ids, r) for (launch, ids), r in zip(slots, repetitions)]


def matchings(d, edges, plan):
    size, used, slots = plan
    end = d
    middle = {}
    for launch, active, r in slots:
        live = set(range(d)).union(middle.values())
        garbage = np.ones(end, dtype=bool)
        garbage[list(live)] = False
        old = np.flatnonzero(garbage)
        pairs = []
        for k in active:
            i, j, sign = edges[k]
            if launch:
                live.remove(i)
                middle[k] = end
                pairs.append((end, i))
                end += 1
            else:
                m = middle.pop(k)
                live.remove(m)
                live.remove(j)
                pairs.append((j, m) if sign > 0 else (m, j))
        for label in sorted(live):
            pairs.append((label, end))
            end += 1
        if old.size % 2:
            old = np.append(old, end)
            end += 1
        assert end <= used and end % 2 == 0
        labels = np.concatenate((np.array(pairs, dtype=np.intp).ravel(),
                                 old, np.arange(end, size)))
        assert labels.size == size and np.all(np.bincount(labels, minlength=size) == 1)
        yield labels.reshape(-1, 2), r
    assert end == used and not middle


def replay(d, edges, plan, chi, expected, psi):
    size = plan[0]
    if size <= 128:
        initial = np.eye(size)
    else:
        initial = np.zeros((size, d + 2))
        initial[:d, :d] = np.eye(d)
        initial[:, d:] = np.random.default_rng(290).normal(size=(size, 2)) / sqrt(size)
    out = initial.copy()
    c, s = cos(chi), sin(chi)
    for pairs, r in matchings(d, edges, plan):
        a, b = pairs.T
        for _ in range(r):
            # Each gather includes both garbage and blanks. Rotate by chi once.
            u, v = out[a], out[b]
            out[a] = c * u + s * v
            out[b] = c * v - s * u
    assert np.max(abs(out.T @ out - initial.T @ initial)) < 3e-12
    assert np.max(abs(out[:d, :d] - expected)) < 2e-13
    result = out[:, :d] @ psi
    assert abs(result @ result - 1) < 2e-12
    assert result[:d] @ result[:d] < 1e-24
    return float(np.linalg.norm(result[:d]))


def herald(d, chi):
    v = np.array([cos(chi), sin(chi)])
    Q = np.outer(v, v)
    I = np.eye(2)
    reader = np.kron(I - Q, I) + np.kron(Q, I[::-1])
    assert np.max(abs(reader.T @ reader - np.eye(4))) < 1e-15
    pointers = np.ones(1)
    for _ in range(d - 1):
        pointers = np.kron(pointers, reader[:2, 0])
    psi = pointers[[(1 << j) - 1 for j in range(d)]]
    p = psi @ psi
    assert 0 < p <= 1
    return psi / sqrt(p), p


def companion(name, chi, coeff):
    d = len(coeff) - 1
    assert d > 0 and coeff[-1] == 1
    A = -np.eye(d, k=1, dtype=int)
    A[-1] = coeff[:-1]
    edges = [(i, j, int(np.sign(A[j, i]))) for i in range(d) for j in range(d)
             for _ in range(abs(A[j, i]))]
    plan = schedule(d, edges)
    calls = len(plan[2])
    psi, p = herald(d, chi)
    assert np.linalg.norm(A @ psi + psi / tan(chi)**2) < 2e-12
    expected = cos(chi)**calls * (np.eye(d) + tan(chi)**2 * A)
    error = replay(d, edges, plan, chi, expected, psi)
    print(f"{name:12} {d:2} {len(edges):5} {calls:5} {plan[1]:6} {plan[0]:6}"
          f" {p:.7f} {error:.2e}")


def exact_fifteen(edges, plan, poly):
    """Use Python integers throughout. Divide out the primitive-angle factor."""
    def imag(m):
        return [(-1)**j * comb(m, 2*j+1) for j in reversed(range((m+1)//2))]

    assert np.array_equal(np.convolve(np.convolve(imag(3), imag(5)), poly), imag(15))
    size = plan[0]
    states = [[int(i == 0)] for i in range(size)]
    for pairs, r in matchings(1, edges, plan):
        for _ in range(r):
            for a, b in pairs:
                x, y = states[a], states[b]
                states[a] = [u + v for u, v in zip(x + [0], [0] + y)]
                states[b] = [v - u for v, u in zip(y + [0], [0] + x)]
    rem = states[0].copy()
    assert len(rem) == 16 and rem[0] == 1
    divisor = [0] * 9
    divisor[::2] = poly[::-1]
    assert divisor[-1] == 1 and abs(divisor[6]) - 1 > comb(10, 8)
    assert sum(divisor[2*i] * 2**(4-i) for i in range(5)) == 145
    assert 145 * 2 > 3**5
    for k in range(len(rem) - len(divisor), -1, -1):
        lead = rem[k + len(divisor) - 1]
        for i, value in enumerate(divisor):
            rem[k + i] -= lead * value
    assert not any(rem)
    print("Exact 15-call return polynomial in tan(chi), ascending", states[0])


def main():
    poly = [1, -92, 134, -28, 1]
    print("Companion     d edges calls   used labels herald    return norm")
    companion("pi/4", pi/4, [-1, 1])
    companion("pi/6", pi/6, [-3, 1])
    companion("pi/8", pi/8, [1, -6, 1])
    companion("pi/10", pi/10, [5, -10, 1])
    companion("pi/12", pi/12, [1, -14, 1])
    companion("golden y", np.arctan(1 / sqrt((1+sqrt(5))/2)), [-1, -1, 1])
    companion("pi/15", pi/15, poly)
    edges = [(0, 0, sign) for sign in (-1, -1, 1)]
    plan = schedule(1, edges, [2, 2, 2, 5, 3, 1])
    assert plan[0] == 16
    exact_fifteen(edges, plan, poly)
    worst = max(replay(1, edges, plan, k*pi/15, np.zeros((1, 1)), np.ones(1))
                for k in (1, 2, 4, 7, 8, 11, 13, 14))
    print(f"All eight primitive angles, 15 calls, 4 bits, no herald, max norm {worst:.2e}")


if __name__ == "__main__":
    main()
