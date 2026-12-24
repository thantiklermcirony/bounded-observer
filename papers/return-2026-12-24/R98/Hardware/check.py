"""R98. Offline reanalysis of Rudinger et al., doi:10.5281/zenodo.5146074.
Python standard library. Exact integer interval checks, rounded display only.
"""
from pathlib import Path
from hashlib import sha256
from itertools import product
from collections import Counter
from math import isqrt, exp

if not __debug__:
    raise RuntimeError("Enable assertions")

DATA = Path(__file__).with_name('PD192v1_QILGST_Q3_ZeroDrive_200515-final.txt')
SHA = '2ce200cc68ab65f508429c5ae61ded7233ecf51b4cb2e87ce9a8b7ee110be972'
N = 1024
SCALE = 6*N
F = ['', 'Gx', 'Gy', 'GxGx', 'GxGxGx', 'GyGyGy']
G = ['', 'Gi', 'Gx', 'Gy', 'Iz']
TIMES = range(500, 2021, 40)
AXES = range(3)
ROWS = range(6)
JOBS = 5*9 + 9 + 4*6*3 + 4*6*3


def load():
    raw = DATA.read_bytes()
    assert sha256(raw).hexdigest() == SHA
    lines = raw.decode('ascii').splitlines()
    outcomes = ['0', '1', 'p0:0', 'p0:1', 'p1:0', 'p1:1']
    header = [f'delay_{t:04} {name} count' for t in TIMES for name in outcomes]
    assert lines[0] == '## Columns = '+', '.join(header)
    records = {t: {} for t in TIMES}
    for line in lines[1:]:
        word, *data = line.split()
        word = word.replace('(', '').replace(')', '').replace('{}', '')
        assert len(data) == len(TIMES)*6
        for i, t in enumerate(TIMES):
            cells = data[6*i:6*i+6]
            assert [c != '--' for c in cells] == ([False]*2+[True]*4 if 'Iz' in word
                                                  else [True]*2+[False]*4)
            counts = [0 if c == '--' else int(c) for c in cells]
            assert min(counts) >= 0 and sum(counts) == N
            assert word not in records[t]
            records[t][word] = counts[0]+counts[2]+counts[4]
    expected = {a+g+b for a, g, b in product(F, G, F)}
    assert len(expected) == 128
    assert all(set(records[t]) == expected for t in TIMES)
    return records


def terms(g, left, right):
    # Each test row acts last. Combine all occurrences of the same word.
    weights = Counter()
    for i, a in left.items():
        for j, b in right.items():
            weights[F[j]+g+F[i]] += a*b
    return weights


def forms():
    diff = [{i: 1, i+3: -1} for i in AXES]
    plus = [{i: 1, i+3: 1} for i in AXES]
    avg = {j: -1 for j in ROWS}
    W = {}
    for g, i, j in product(G, AXES, AXES):
        W[g, i, j] = terms(g, diff[i], {j: 3, j+3: -3})
    for i, j in product(AXES, repeat=2):
        W['S', i, j] = terms('', plus[i], {j: 3, j+3: -3})
    for kind, g, i, j in product(['d', 'w'], G[1:], AXES, ROWS):
        left = (diff if kind == 'd' else plus)[i]
        coefs = terms(g, left, {j: 6})
        coefs.update(terms('', left, avg))
        W[kind, g, i, j] = coefs
    assert len(W) == JOBS
    return W


def estimate(data, w):
    v = sum(data[k]*a for k, a in w.items())
    rad2 = (15*N//2)*sum(a*a for a in w.values())
    rad = isqrt(rad2-1)+1
    return v, rad, N*sum(abs(a) for a in w.values())


def det(v):
    a, b, c, d, e, f, g, h, i = v
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)


def determinant(B, g):
    cells = [B[g, i, j] for i, j in product(AXES, repeat=2)]
    corners = product(*[(v-r, v+r) for v, r, _ in cells])
    values = [det(v) for v in corners]
    return det([v for v, _, _ in cells]), min(values), max(values)


def test_rank(B, bias=0):
    # Optional bias in percentage points per distinct circuit.
    def upper(*key):
        v, r, cost = B[key]
        return 100*(abs(v)+r)+bias*cost

    def lower(*key):
        v, r, cost = B[key]
        return 100*(abs(v)-r)-bias*cost

    gap = min(lower('', i, i)-sum(upper('', i, j) for j in AXES if i != j) for i in AXES)
    assert gap > 0
    candidates = []
    for g, i, j in product(G[1:], AXES, ROWS):
        bound = sum(upper('S', i, k) for k in AXES)*max(upper('d', g, k, j) for k in AXES)
        lhs = lower('w', g, i, j)
        candidates.append((lhs*gap-bound, g, i, j))
    best = max(candidates)
    return best[0], best[0]/(gap*100*SCALE), gap/(100*SCALE), best[1:]



def det4(v):
    # Expansion along the first pair of rows.
    a, b, c, d, e, f, g, h, i, j, k, l, m, n, o, p = v
    return ((a*f-b*e)*(k*p-l*o) - (a*g-c*e)*(j*p-l*n)
            + (a*h-d*e)*(j*o-k*n) + (b*g-c*f)*(i*p-l*m)
            - (b*h-d*f)*(i*o-k*m) + (c*h-d*g)*(i*n-j*m))


def minor_bound(B, bias=0):
    # Insert Iz after the empty prefix and test the first suffix pair.
    rows = [[B['', i, j] for j in AXES]+[B['d', 'Iz', i, 0]] for i in AXES]
    cells = sum(rows, [])+[B['S', 0, j] for j in AXES]+[B['w', 'Iz', 0, 0]]
    values = [(100*(v-r)-bias*w, 100*(v+r)+bias*w) for v, r, w in cells]
    return min(map(det4, product(*values)))


def main():
    data, W = load(), forms()
    risk = 2*len(TIMES)*len(W)*exp(-15)
    assert risk < .005
    print('Rudinger et al. doi:10.5281/zenodo.5146074 (CC BY 4.0)')
    print('SHA256', SHA)
    print('128 circuits x 39 delays x 1024 shots =', 128*39*N)
    print('Simultaneous linear forms', len(TIMES)*len(W), 'union bound %.7f' % risk)
    risk2 = 2*128*len(TIMES)*exp(-2*N*.09**2)
    assert risk+risk2 < .01
    print('Separate within-circuit 9pp boxes, union bound %.7f' % risk2)
    print('ns  det(T)  Gi/T    Gx/T    Gy/T    Iz/T        |Iz/T| upper  rank margin  4x4 lower')
    rejected, denominator, iz_upper = [], [], []
    minors, weak_ratios = [], []
    for t in TIMES:
        B = {k: estimate(data[t], w) for k, w in W.items()}
        values = {g: determinant(B, g) for g in G}
        base, lo, hi = values['']
        assert lo > 0
        denominator.append(lo/SCALE**3)
        nz, margin, gap, which = test_rank(B)
        if nz > 0:
            rejected.append((t, which))
        num = max(abs(v) for v in values['Iz'][1:])
        iz_upper.append(num/lo)
        lower = minor_bound(B)
        if lower > 0:
            minors.append(t)
        weak = {k: (100*v, 9*cost, 0) for k, (v, r, cost) in B.items()}
        den2 = determinant(weak, '')[1]
        num2 = max(abs(q) for q in determinant(weak, 'Iz')[1:])
        assert den2 > 0 and num2*10 < 3*den2
        weak_ratios.append(num2/den2)
        print('%4d %.6f %.5f %.5f %.5f %+.8f   %.6f        %+.6f     %+.6f' %
              (t, base/SCALE**3, *(values[g][0]/base for g in G[1:]), num/lo, margin, lower/(100*SCALE)**4))
        if t == 500:
            systematic = minor_bound(B, 4)
            weak_minor = minor_bound(weak)
            assert systematic > 0 and weak_minor > 0
            example = B['w', 'Iz', 0, 0][0]/SCALE, gap, systematic/(100*SCALE)**4
        if t == 2020:
            assert num*1000 < 32*lo
            for g in ['Gi', 'Gx', 'Gy']:
                assert values[g][1] < hi and values[g][2] > lo
    print('min det(T) lower %.7f, max absolute Iz ratio upper %.7f' %
          (min(denominator), max(iz_upper)))
    print('rank witness positive (ns, insertion, test pair, prefix)', rejected)
    print('4x4 positive lower bound (ns)', minors)
    print('500 ns: observed w %.7f, dominance lower %.7f, 4x4 lower allowing 4pp bias %.7f' % example)
    print('Within-circuit only: maximum Iz bound %.7f and 2020 ns bound %.7f' %
          (max(weak_ratios), weak_ratios[-1]))
    print('Within-circuit only: 500 ns 4x4 lower %.7f' % (weak_minor/(10000*SCALE)**4))
    print('2020 ns simultaneous enclosures (rounded)')
    for g in G:
        v, low, high = values[g]
        if g == '':
            print('baseline determinant [%.7f, %.7f]' % (low/SCALE**3, high/SCALE**3))
        else:
            box = [u/d for u in (low, high) for d in (lo, hi)]
            print('%s ratio [%.7f, %.7f]' % (g, min(box), max(box)))
    print('T and T_Iz at 2020 ns (integer numerators over 6144)')
    for g in ['', 'Iz']:
        for i in AXES:
            print([B[g, i, j][0] for j in AXES])
    print('Conditional on independent shots. No claim of a fitted physical gate set.')


if __name__ == '__main__':
    main()
