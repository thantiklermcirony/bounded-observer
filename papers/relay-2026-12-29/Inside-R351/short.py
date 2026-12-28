"""R351. Exhaustive quarter-step return test, integer arithmetic, standard library."""
from collections import Counter
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

EDGES = tuple(combinations(range(4), 2))
B = tuple(tuple(int(v == a) - int(v == b) for v in range(4)) for a, b in EDGES)
BT = tuple(zip(*B))
CASES = ((0, 1, 2), (0, 1, 3), (0, 1, 4))  # S, T, P with e central in P
GAMMA = (1,) * 6 + (-1,) * 4
MASKS = tuple(product((1, -1), repeat=3))

def dot(x, y):
    return sum(a*b for a, b in zip(x, y))

def diag(rows, i):
    return tuple(4*int(i == j) - dot(rows[i], r) for j, r in enumerate(rows))

# Bond coordinates first. Physical vertex amplitudes are -i times stored ones.
A = tuple(diag(B, i) + tuple(-2*x for x in b) for i, b in enumerate(B)) + tuple(
    tuple(2*x for x in b) + diag(BT, i) for i, b in enumerate(BT))
AT = tuple(zip(*A))
assert len(A) == 10 and all(len(row) == 10 for row in A)
for i, row in enumerate(A):
    for j, other in enumerate(A):
        assert dot(row, other) == 16*int(i == j)
        assert AT[i][j] == GAMMA[i]*GAMMA[j]*row[j]

def basis(e):
    return tuple(int(i == e) for i in range(10))

def step(x, a=A):
    return tuple(dot(row, x) for row in a)

def flip(x, marks, mask):
    y = list(x)
    for k, s in zip(marks, mask):
        y[k] *= s
    return tuple(y)

def halves(length, a):
    # One common mask string across all three hidden incidences.
    states = [tuple(step(basis(marks[0]), a) for marks in CASES)]
    for _ in range(1, length):
        states = [tuple(step(flip(x, marks, mask), a) for x, marks in zip(xs, CASES))
                  for xs in states for mask in MASKS]
    assert len(states) == 8**(length-1)
    return states

def returns(n):
    # No deduplication. Pair every prefix with every reversed suffix.
    if n == 1:
        yield (A[0][0],)*3
        return
    p = n//2
    front, back = halves(p, A), halves(n-p, AT)
    for xs in front:
        for ys in back:
            # Split the dot product into the three marked terms and the rest.
            parts = []
            for x, y, (e, f, g) in zip(xs, ys, CASES):
                a, b, c = x[e]*y[e], x[f]*y[f], x[g]*y[g]
                parts.append((dot(x, y)-a-b-c, a, b, c))
            for i, j, k in MASKS:
                yield tuple(d+i*a+j*b+k*c for d, a, b, c in parts)

def exhaustive():
    print("Masks at n-1 cuts. Bit 1 means certain return, 0 means certain absence.")
    print("n  words   deterministic S,T,P        deterministic S,T (any P)")
    total = 0
    for n in range(1, 8):
        triples, pairs = Counter(), Counter()
        count = 0
        den = 4**n
        for aa in returns(n):
            assert all(abs(v) <= den for v in aa)
            bits = ''.join('0' if v == 0 else '1' if abs(v) == den else '?' for v in aa)
            if '?' not in bits[:2]:
                pairs[bits[:2]] += 1
                if '?' not in bits:
                    triples[bits] += 1
            count += 1
        assert count == 8**(n-1)
        assert set(triples) <= ({'000', '111', '110'} if n == 6 else {'000', '111'})
        if n == 6:
            assert triples['110'] > 0
        if n < 5:
            assert set(pairs) <= {'00', '11'}
        if n == 5:
            assert pairs['10'] + pairs['01'] > 0
        total += count
        def show(counts):
            return ' '.join(k+'='+str(v) for k, v in sorted(counts.items())) or '-'
        print(f'{n} {count:7d}   {show(triples):27s}{show(pairs)}')
    print("Total words:", total)

def schedule():
    results = Counter()
    for triple in combinations(range(6), 3):
        degrees = [sum(v in EDGES[m] for m in triple) for v in range(4)]
        shape = 'star' if max(degrees) == 3 else 'triangle' if min(degrees) == 0 else 'path'
        for e in triple:
            f, g = (v for v in triple if v != e)
            x = basis(e)
            memory = 0
            seen = []
            for t in range(1, 17):
                x = step(x)
                if t in {2, 4, 8, 9, 13, 14}:
                    x = flip(x, (f, g), (-1, -1))
                if t in {6, 11}:
                    # The tick-11 swap fixes memory 0, including for partial returns.
                    swap = (1, 0, 2) if t == 6 else (0, 2, 1)
                    label = '0' if x[e] == 0 else '1' if abs(x[e]) == 4**t else '?'
                    seen.append(label)
                    assert label != '?' or swap[memory] == memory
                    if label == '1':
                        memory = swap[memory]
            assert abs(x[e]) == 4**16 and dot(x, x) == 16**16
            assert (shape == 'path') == (memory == 0)
            results[shape, ''.join(seen), memory] += 1
    assert sum(results.values()) == 60
    decoded = {(shape, bit) for shape, _, bit in results}
    assert len(decoded) == 3 and {bit for _, bit in decoded} == {0, 1, 2}
    print("16-quarter schedule, every launch restored up to sign.")
    print("shape, returns at 6 and 11 (? = partial), memory, count")
    for (kind, seen, bit), num in sorted(results.items()):
        print(kind, seen, bit, num)

if __name__ == '__main__':
    exhaustive()
    schedule()
