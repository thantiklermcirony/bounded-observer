"""R444. Synthetic checks of the phase-then-shift history register.

Python 3.11 and NumPy. The register starts in P/r, where P projects onto
coordinates 0,...,r-1. The extra column index in the checks is for the
Hilbert-Schmidt inner product, not a second physical register.
"""
import os
for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"
from collections import defaultdict
from math import comb, isqrt
import numpy as np


def width(n, budget):
    return max(comb(j, k) for j in range(n+1) for k in range(j+1)
               if j+k <= budget)


def colex_table(n):
    # Bit zero is the first letter. Sorting by the resulting integer orders
    # each type by its last differing position, independently of the update.
    count = [0]*(n+1)
    index = []
    for word in range(1 << n):
        k = word.bit_count()
        index.append(count[k])
        count[k] += 1
    return index


def transition(tag, i, budget, r):
    """Parent counters (depth, ones, split depth or -1, split ones)."""
    j, k, p, h = tag
    if j+1+k+i > budget:
        # Parent, incoming bit and warning tick are copied. No digit update.
        return ("red", j+1, tag, i), 0, 0
    phase = shift = 0
    if p == -1 and comb(j+1, k+i) <= r:
        phase = i*comb(j, k+1)
    else:
        if p == -1:
            p, h = j, k
        shift = i*comb(j-p, k-h+1)
    return (j+1, k+i, p, h), phase, shift


def gram(rows, m, r, dense):
    """Check tr((P/r) U_x^* U_y) for each pair sharing the control tag."""
    # Different shifts give no common output row at any fixed source column.
    # Within a shift the exact Gram entries are sums of r-th roots of unity.
    by_shift = defaultdict(set)
    for _, a, b in rows:
        assert 0 <= b < m and 0 <= a < r and a not in by_shift[b]
        by_shift[b].add(a)
    if dense:
        # Apply the shifted-phase formula to P explicitly, including wrap.
        images = np.zeros((len(rows), m, r), complex)
        x = np.arange(r)
        for s, (_, a, b) in enumerate(rows):
            images[s, (x+b) % m, x] = np.exp(2j*np.pi*a*x/r)
        z = images.reshape(len(rows), -1)
        assert np.max(abs(z.conj() @ z.T/r - np.eye(len(rows)))) < 2e-12
    return len(rows)*(len(rows)-1)//2


def verify(n, budget, r, index):
    W = width(n, budget)
    assert 1 <= r <= isqrt(W)
    m = max(r, ((n+1)*W+r-1)//r)
    assert (n+1)*W <= m*r < (n+1)*W+r and r <= m
    # Check the Fourier Gram used in every equal-shift group.
    mat = np.exp(2j*np.pi*np.outer(np.arange(r), np.arange(r))/r)
    assert np.max(abs(mat.conj() @ mat.T/r - np.eye(r))) < 2e-12
    # Active lists store (chronological bit mask, phase, shift). The sets of
    # control tags are classical indices of orthogonal subspaces.
    active = {(0, 0, -1, 0): [(0, 0, 0)]}
    stopped = set()
    quiet_pairs = red_pairs = 0
    for j in range(n):
        next_active = defaultdict(list)
        used = set()
        count = 0
        for tag, rows in active.items():
            assert tag[0] == j
            for i in (0, 1):
                out, da, db = transition(tag, i, budget, r)
                # For fixed incoming i, no two distinct controls merge.
                assert (i, out) not in used
                used.add((i, out))
                if out[0] == "red":
                    assert out[1:] == (j+1, tag, i) and da == db == 0
                    assert out not in stopped
                    stopped.add(out)  # Old warnings retain their own labels.
                    red_pairs += gram(rows, m, r, n <= 6)
                    continue
                for old, a, b in rows:
                    word = old | (i << j)
                    next_active[out].append((word, (a+da) % r, (b+db) % m))
                    count += 1
        assert count == sum(comb(j+1, k) for k in range(j+2)
                            if j+1+k <= budget)
        for (length, k, p, h), rows in next_active.items():
            assert length == j+1 and length+k <= budget
            if p == -1:
                assert len(rows) == comb(length, k) <= r
            else:
                width0, width1 = comb(p, h), comb(length-p, k-h)
                assert width0 <= r < (p+1)*width0
                assert width0*width1 <= comb(length, k) <= W
                assert width1 <= m
            for word, a, b in rows:
                assert word.bit_count() == k
                if p == -1:
                    assert a == index[word] and b == 0
                else:
                    head = word % (1 << p)
                    first = (word >> p) & 1
                    assert head.bit_count() == h and comb(p+1, h+first) > r
                    assert a == index[head] and b == index[word >> p]
            quiet_pairs += gram(rows, m, r, n <= 6)
        active = next_active
    return W, m, quiet_pairs, red_pairs


def wrap(index):
    # Using the same running colex rank in BOTH phase and shift fields loses
    # distinctions when their periods have a large common factor.
    n, budget, r = 13, 15, 17
    W, m, _, _ = verify(n, budget, r, index)
    assert (W, m) == (330, 272) and m % r == 0
    words = [x for x in range(1 << 11) if x.bit_count() == 4]
    chosen = [words[0], words[m]]
    assert [index[x] for x in chosen] == [0, m]
    naive, proper, tags = [], [], []
    for word in chosen:
        tag = (0, 0, -1, 0)
        bad = np.eye(m, r, dtype=complex)
        good = bad.copy()
        for j in range(11):
            i = (word >> j) & 1
            inc = i*comb(j, tag[1]+1)
            # Naive periodic phase followed by a shift of the same size.
            angles = (inc*np.arange(m)) % r
            bad = np.roll(np.exp(2j*np.pi*angles[:, None]/r)*bad, inc, axis=0)
            tag, da, db = transition(tag, i, budget, r)
            good[:r] *= np.exp(2j*np.pi*da*np.arange(r)[:, None]/r)
            good = np.roll(good, db, axis=0)
        naive.append(bad)
        proper.append(good)
        tags.append(tag)
    bad_overlap = abs(np.vdot(*naive))/r
    good_overlap = abs(np.vdot(*proper))/r if tags[0] == tags[1] else 0
    assert abs(bad_overlap-1) < 1e-12 and good_overlap < 1e-12
    print("Wrap test at N=13, B=15, r=17, m=272. Type (11,4), ranks 0 and 272.")
    print("Chronological words", *(f"{x:011b}"[::-1] for x in chosen))
    print(f"Absolute weighted overlaps: lockstep {bad_overlap:.1f}, split {good_overlap:.1f}.")


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    index = colex_table(13)
    cases = quiet = red = 0
    for n in range(1, 10):
        for budget in range(2*n+1):
            for r in range(1, isqrt(width(n, budget))+1):
                _, _, q_pairs, r_pairs = verify(n, budget, r, index)
                cases += 1
                quiet += q_pairs
                red += r_pairs
    print(f"All {cases} cases N=1..9, B=0..2N, r=1..floor(sqrt(W)).")
    print(f"Within-tag distinct pairs: quiet {quiet}, first warning {red}.")
    print("No fixed-input counter mergers. Dense weighted Gram checks through N=6.")
    print("  N   B    W    r     m     mr   (control tags excluded)")
    for n, budget in [(9, 0), (9, 9), (9, 13), (12, 12), (12, 17), (12, 24)]:
        for r in sorted({1, isqrt(width(n, budget))}):
            W, m, _, _ = verify(n, budget, r, index)
            print(f"{n:3d} {budget:3d} {W:4d} {r:4d} {m:5d} {m*r:6d}")
    wrap(index)


if __name__ == "__main__":
    main()
