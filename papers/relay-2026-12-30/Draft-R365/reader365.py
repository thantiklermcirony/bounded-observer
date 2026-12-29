"""R365. Finite challenge reader. Standard library, deterministic, no writes."""
from fractions import Fraction
from math import comb, pi, sqrt

TRIALS = 32
K = TRIALS


def split(i):
    return i >> 2, i >> 1 & 1, i & 1


def shift(i):
    return (i + 1) % 8


def labels_and_scores():
    assert ''.join(str(i // 2) for i in range(8)) == '00112233'
    assert sorted(map(shift, range(8))) == list(range(8))
    # Check the unnormalised Hadamard sign table, including orthogonality.
    for r in range(2):
        for u in range(2):
            assert sum((-1)**((r+u)*b) for b in range(2)) == 2*(r == u)
    for i in range(8):
        l, r, s = split(i)
        assert split(shift(i)) == (l ^ (2*r+s == 3), r ^ s, 1-s)
        for b in range(2):
            v = 4*l + 2*b + s
            actual = shift(shift(v))
            leaked = 4*(l ^ b) + 2*(1-b) + s
            assert actual == leaked
            assert split(actual) == (l ^ b, 1-b, s)
    # Histories stay orthogonal. Coalesce by current source state for counts.
    for start in range(8):
        hist = {start: 1}
        for k in range(1, K+1):
            new = {}
            for i, count in hist.items():
                l, _, s = split(i)
                for b in range(2):
                    j = shift(shift(4*l+2*b+s))
                    assert l ^ split(j)[0] == b
                    new[j] = new.get(j, 0) + count
            hist = new
            assert sum(hist.values()) == 2**k
        assert sum(Fraction(n, 2**K) for n in hist.values()) == 1
    # Check reversible local residual encoding and every one-round outcome.
    for prev in range(2):
        for b in range(2):
            outputs = set()
            for l in range(2):
                for r in range(2):
                    dl, dr = l ^ prev ^ b, r ^ 1 ^ b
                    assert (dl ^ prev ^ b, dr ^ 1 ^ b) == (l, r)
                    outputs.add((dl, dr))
                    assert sorted((m+dl) % (K+1) for m in range(K+1)) == list(range(K+1))
            assert len(outputs) == 4
    # Rival with U^2 = H tensor H on visible bits has four equally
    # probable new labels for each b. Exactly two give each parity.
    count = [1] + [0]*K
    for _ in range(K):
        new = [0]*(K+1)
        for m, v in enumerate(count):
            if v:
                new[m] += 4*v
                new[m+1] += 4*v
        count = new
    assert count == [4**K * comb(K, m) for m in range(K+1)]
    assert 4*sum(count) == 2**(2+3*K)
    print('Eight source addresses and both challenge branches: S^2, parity, leak replica OK')
    print('Target histories per initial visible label =', 2**K)
    print('Distinct transcripts: target 2^34, full rival 2^98')
    print('Full rival, no misses =', Fraction(count[0], sum(count)))
    print('All 33 miss scores, reversible residual coding and local inverse OK')


def links():
    # Lower and upper case distinguish the two sides only in L/r.
    return ['r', 'L'] + ['H','b','S','S','r','L']*K + ['score']*K


def clock(extra=0):
    gates = links() + ['local']*extra
    n = len(gates)
    assert n == 226+extra
    # In the symmetric spin subspace, a single-bit flip connects shells
    # j-1,j with count j*C(n,j). Squared normalised coupling follows.
    support = set()
    cross = {}
    for j, gate in enumerate(gates, 1):
        pairs = j*comb(n, j)
        assert pairs == (n-j+1)*comb(n, j-1)
        w2 = j*(n-j+1)
        assert pairs**2 == w2*comb(n, j)*comb(n, j-1)
        if gate not in ('L', 'S'):
            continue
        cross[j] = w2
        # Project right tape targets to their X eigenbases. For L copies
        # use the union over all minus eigenspaces. For S the crossing
        # residual maps right address 3 to 0. Each vertex occurs once.
        arrows = [(3, 0)] if gate == 'S' else [(u, u) for u in range(4)]
        for a, b in arrows:
            vertices = {(j-1, a), (j, b)}
            assert support.isdisjoint(vertices)
            support.update(vertices)
    assert len(cross) == 97
    largest = max(cross.values())
    where = [j for j in cross if cross[j] == largest]
    if not extra:
        assert largest == 12882 and where == [113, 114]
        print('Logical links =', n, 'clock dimension =', n+1)
        print('Crossing links =', len(cross), 'maximum at', where)
        print('Sequential pulse budget, separate ticks = %.9f, compiled pairs = %.9f'
              % (97*pi/4, 65*pi/4))
        print('All crossing residual supports are disjoint')
    print('N=%d: omega*T=%.9f, chi/omega=sqrt(%d), T*chi=%.9f'
          % (n, pi/2, largest, pi*sqrt(largest)/2))


if __name__ == '__main__':
    labels_and_scores()
    for added in (0, 64, 96):
        clock(added)
