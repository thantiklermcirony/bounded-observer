"""R287. Read a uniform legal bridge in one forward pass.

Inputs and effect
-----------------
The starting height a in [0,S] is supplied before the window. The
ending height b is NOT supplied. Each letter h,k,u,d has charge
1,1,0,2 respectively, with height change e=1-charge. Count h and k
separately. At the end one obtains failure or a height b. Write U_ab
for the normalized uniform sum of every legal length-n word from a to b,
with U_ab=0 if unreachable. The effect of outcome b is exactly

    |U_ab><U_ab|.

The failure effect is the complementary projection. The measurement
can destroy its input. It does not return the projected word.

Merge
-----
Let C_t(i) count legal prefixes starting at a and ending at i. Start
with C_0(i)=[i=a], and use

    C_(t+1)(j) = C_t(j-1) + 2 C_t(j) + C_t(j+1)

with zero exterior. Preserve a single memory ket |i> per reachable
height. At step t+1 the row for j combines all |i,letter> with i+e=j,
giving coefficient sqrt(C_t(i)/C_(t+1)(j)). Only positive denominators
are used. The rows have disjoint supports and unit norm. Reject their
orthogonal complements, including paths outside the interval. On pass
keep the row label j coherent. Along every legal word the coefficients
telescope to 1/sqrt(C_n(b)), while an illegal word has amplitude zero.
This proves the claimed operator identity on all inputs by linearity,
including arbitrary entanglement with an unmeasured suffix.

Physical implementation
-----------------------
Use a store whose physical charge is S-i, initially S-a. On a row marked
j the total incoming charge is S-j+1. Rotate its unit vector to |j,h>
within that sector. A reflection about the normalized sum of these two
unit vectors suffices, with no singularity since their overlap is
nonnegative. Sectors without a reachable row may use identity. An
unreachable in-range sector cannot be populated after successful
prefixes. An exit sector has total charge 0 or S+2, so has no h output.
Measure only whether the outgoing cell is h, discharging exactly one
pair on every pass. Learning the running height or which holding letter
entered would in general destroy the intended coherence. After the
last pass read the store charge and report b=S-charge. Off-code input,
if possible, requires a separate code check preserving all four letters.

The carried register needs S+1 logical levels with charge width S, hence
energy width 4S in the pair model. The clock, a and path counts are
classical. One can precompute n tables or retain two adjacent rows of
S+1 counts, each at most 4^n, plus the program index. No successful
outcome record except the terminal height is needed. This prices neither
precision nor synthesis of arbitrary sector rotations. There is no
absolute phase reference, gate optimality or unknown-start guarantee.

When using two measured fringes, require each measured displacement
walk to have span exactly S. If the relative walk is X with X_0=0,
its only possible starting height is -min X and its final height is
X_last-min X. Use the left final height as a. Compare the reported b
to the right starting height after measuring the right fringe. Reject
missing spans, illegal spans, disagreement or any failed merge. Every
trial remains in the denominator. The endpoint test can be deferred
to this classical comparison because b labels orthogonal charges.
The last numerical check compares this causal ordering to a joint
projection with both fringe records specified on a coherent input.
"""

from itertools import accumulate, product
from math import sqrt
from random import Random


STEPS = (0, 0, 1, -1)  # physical letters h,k,u,d


def close(x, y):
    assert abs(x-y) < 3e-12, (x, y)


def build(counts):
    """Full rotations including failure outcomes, grouped by physical charge."""
    s = len(counts)-1
    pad = [0, *counts, 0]
    new = [l + 2*m + r for l, m, r in zip(pad, pad[1:], pad[2:])]
    blocks = [[] for _ in range(s+3)]
    for i, letter in product(range(s+1), range(4)):
        blocks[s-i+1-STEPS[letter]].append((i, letter))
    pass_rows = [[] for _ in new]
    for charge, basis in enumerate(blocks):
        j = s+1-charge
        target = (j, 0)
        assert all(i+STEPS[letter] == j for i, letter in basis)
        if not 0 <= j <= s:
            assert target not in basis
            continue  # identity and every output fails
        if not new[j]:
            assert all(not counts[i] for i, _ in basis)
            continue  # unreachable on any successful prefix
        row = [sqrt(counts[i]/new[j]) for i, _ in basis]
        v = [x+(pair == target) for x, pair in zip(row, basis)]
        norm = sum(x*x for x in v)
        rot = [[2*x*y/norm - (i == r) for r, y in enumerate(v)]
               for i, x in enumerate(v)]
        for i, x in enumerate(rot):
            for r, y in enumerate(rot):
                close(sum(a*b for a, b in zip(x, y)), int(i == r))
        actual = rot[basis.index(target)]
        for pair, x, goal in zip(basis, actual, row):
            close(x, goal)
            if counts[pair[0]]:
                pass_rows[j].append((*pair, x))
    return new, pass_rows


def read(s, a, n):
    """Propagate the physical pass rows on every literal input column."""
    counts = [int(i == a) for i in range(s+1)]
    columns = [{} for _ in counts]
    columns[a][()] = 1.0
    for _ in range(n):
        counts, rows = build(counts)
        columns = [{path+(letter,): coeff*amp
                    for i, letter, coeff in row
                    for path, amp in columns[i].items()} for row in rows]
    for row, expected in zip(columns, counts):
        assert len(row) == expected
        close(sum(v*v for v in row.values()), int(expected > 0))
    return columns


def walk(word):
    return list(accumulate((STEPS[c] for c in word), initial=0))


def literal(s, a, n):
    groups = [[] for _ in range(s+1)]
    for word in product(range(4), repeat=n):
        x = walk(word)
        if a+min(x) >= 0 and a+max(x) <= s:
            groups[a+x[-1]].append(word)
    return groups


def check_words(s, a, n):
    rows = read(s, a, n)
    groups = literal(s, a, n)
    for row, group in zip(rows, groups):
        assert set(row) == set(group)
        for word in group:
            close(row[word], 1/sqrt(len(group)))
        if len(group) >= 2:
            # A zero-sum two-word coherence must never give this b.
            close(row[group[0]]-row[group[-1]], 0)
    return sum(map(len, groups))


def fringes(s, m, n):
    """Independent row contraction versus explicit joint bridge overlap."""
    rng = Random(287+10*s+m)
    joint = {word: complex(rng.uniform(-1, 1), rng.uniform(-1, 1))
             for word in product(range(4), repeat=2*m+n)}
    norm = sum(abs(v)**2 for v in joint.values())
    weights = [read(s, a, n) for a in range(s+1)]
    ends = {}
    for word in product(range(4), repeat=m):
        x = walk(word)
        if max(x)-min(x) == s:
            ends[word] = (-min(x), x[-1]-min(x))
    # Left record first, middle amplitudes next, right record last.
    store = {}
    for word, amp in joint.items():
        left, mid, right = word[:m], word[m:m+n], word[m+n:]
        if left not in ends:
            continue
        a = ends[left][1]
        for b, row in enumerate(weights[a]):
            if mid in row:
                key = (left, b, right)
                store[key] = store.get(key, 0j) + row[mid]*amp
    actual = sum(abs(v)**2 for (_, b, y), v in store.items()
                 if y in ends and b == ends[y][0])
    expected = 0.0
    groups = [literal(s, a, n) for a in range(s+1)]
    for x, y in product(ends, repeat=2):
        mid = groups[ends[x][1]][ends[y][0]]
        if mid:
            expected += abs(sum(joint[x+t+y] for t in mid))**2/len(mid)
    close(actual/norm, expected/norm)
    assert 0 < actual < norm
    return len(joint)


if __name__ == "__main__":
    windows = words = legal = 0
    for width in range(7):
        for start, length in product(range(width+1), range(1, 7)):
            legal += check_words(width, start, length)
            words += 4**length
            windows += 1
    print(f"{windows} windows, {words} literal columns, {legal} legal.")
    print("All charge rotations, terminal labels and equal amplitudes checked.")
    total = sum(fringes(d, 2, 3) for d in (0, 1, 2))
    print(f"Three coherent two-fringe tests, {total} input amplitudes, "
          "joint and sequential projections agree.")
