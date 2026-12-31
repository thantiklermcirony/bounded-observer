"""R537. Exact clock comparisons and a finite reversible race. Python 3.11."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def solve(eq, gt):
    """Return integer times and costs, or an integer cancellation certificate.

    Each row applied to the unknowns must be zero (eq) or strictly positive
    (gt). Eliminate equalities, then use Fourier-Motzkin for small archives.
    Append an identity matrix to track the provenance of each row.
    """
    rows = eq + gt
    k, n = len(eq), len(rows[0])
    aug = [r + [int(i == j) for j in range(len(rows))] for i, r in enumerate(rows)]
    e, g = aug[:k], aug[k:]
    stack = []

    def eliminate(a, b, i):
        # Replace b with a positive multiple of b plus a multiple of a.
        scale = abs(a[i])
        sign = 1 if a[i] > 0 else -1
        v = [scale*y - sign*b[i]*x for x, y in zip(a, b, strict=True)]
        d = gcd(*v) or 1
        return [x//d for x in v]

    while e:
        a = e.pop()
        if not any(a[:n]):
            continue
        i = next(j for j in range(n) if a[j])
        stack.append((i, a, []))
        e = [eliminate(a, b, i) for b in e]
        g = [eliminate(a, b, i) for b in g]
    while g:
        for a in g:
            if not any(a[:n]):
                w = a[n:]
                assert min(w[k:]) >= 0 and sum(w[k:]) > 0
                assert all(dot(w, col) == 0 for col in zip(*rows, strict=True))
                return False, w
        i = next(j for j in range(n) if any(a[j] for a in g))
        stack.append((i, None, g))
        pos, neg = [a for a in g if a[i] > 0], [b for b in g if b[i] < 0]
        g = [a for a in g if not a[i]] + [eliminate(a, b, i) for a in pos for b in neg]
    x = [F(0)] * n
    for i, a, bounds in reversed(stack):
        if a:
            x[i] = -dot(a[:n], x) / a[i]
        else:
            lo = [-dot(r[:n], x)/r[i] for r in bounds if r[i] > 0]
            hi = [-dot(r[:n], x)/r[i] for r in bounds if r[i] < 0]
            x[i] = ((max(lo)+min(hi))/2 if lo and hi else
                    max(lo)+1 if lo else min(hi)-1)
    scale = lcm(*(a.denominator for a in x))
    v = [int(a*scale) for a in x]
    assert all(dot(a, v) == 0 for a in eq) and all(dot(a, v) > 0 for a in gt)
    return True, v


def archive(paths, orders):
    """Each path is (start, end, word). Each order is (earlier, later)."""
    events = sorted({x for r in paths+orders for x in r[:2]})
    links = sorted(set(''.join(w for _, _, w in paths)))

    def gap(a, b):
        return [int(x == b)-int(x == a) for x in events]

    eq = [gap(a, b)+[-w.count(c) for c in links] for a, b, w in paths]
    gt = [gap(a, b)+[0]*len(links) for a, b in orders]
    gt += [[0]*len(events)+[int(c == d) for d in links] for c in links]
    return solve(eq, gt)


def races():
    pair = [('s', 'p', 'AAB'), ('s', 'q', 'BAAA')]
    feasible, cert = archive(pair, [('q', 'p')])
    assert not feasible and archive(pair, [('p', 'q')])[0]
    print('AAB loses to BAAA. Signed passage, order and A,B positivity weights', cert)
    # At successive launches send two packets from one site to a second.
    # Impose no clock synchrony. Check all orientations of all six races.
    races4 = list(combinations('ABCD', 2))
    paths, order = [], []
    for i, (a, b) in enumerate(races4):
        paths += [(f's{i}', f'p{i}', a), (f's{i}', f'q{i}', b)]
        if i:
            order += [(f's{i-1}', f's{i}')]
    count = 0
    for bits in product((0, 1), repeat=6):
        choice = [(f'p{i}', f'q{i}')[::1-2*b] for i, b in enumerate(bits)]
        count += archive(paths, order+choice)[0]
    assert count == 24
    print('Four routes, six races. Static explanations', count, 'of 64')
    # B length 6, speed 1 before 6 and 1/beta afterwards. G(t)=6+beta*t.
    # The first two A traversals take D each, the last three one each.
    cases = 0
    for D, beta in product((F(j, 8) for j in range(8, 21)),
                           (F(j, 10) for j in range(4, 21))):
        assert 2*D < 6
        assert (6 + beta*2*D > 6 + 3) == (beta > 3/(2*D))
        cases += 1
    print('Exact reference threshold 3/(2D) checked on', cases, 'piecewise flows')


def move(x, j, start, length, reverse=False):
    # Rotate only B cells once more in the fast phase. Joint rotation last.
    if reverse:
        x = (x-1) % length
    if j < 6 and start <= x < start+12:
        x = start + (x-start+(-1 if reverse else 1)) % 12
    return x if reverse else (x+1) % length


def mark(p, q, s):
    hit = int(p == 16) + 2*int(q == 18)
    return hit-s if s in (0, hit) else s


def step(state):
    j, p, q, s = state
    p, q = move(p, j, 4, 17), move(q, j, 0, 19)
    return (j+1) % 16, p, q, mark(p, q, s)


def undo(state):
    j, p, q, s = state
    j = (j-1) % 16
    return j, move(p, j, 4, 17, True), move(q, j, 0, 19, True), mark(p, q, s)


def recurrent():
    count = 0
    for state in product(range(16), range(17), range(19), range(4)):
        assert undo(step(state)) == state == step(undo(state))
        count += 1
    print('Two inverse identities verified on all', count, 'states')
    initial = state = (0, 0, 0, 0)
    hits = []
    for t in range(1, count+1):
        state = step(state)
        if t <= 16:
            _, p, q, s = state
            if p == 16 or q == 18:
                hits.append((t, p == 16, q == 18, s))
            assert s == (0 if t < 12 else 2)
        if state == initial:
            break
    assert state == initial and t > 16
    assert hits == [(12, False, True, 2), (14, True, False, 2)]
    print('Initial hits (tick, AAB, BAAA, memory)', hits)
    print('First return of the prepared state after', t, 'steps')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    races()
    recurrent()
