"""Finite reference checks for a three-list ring. Standard library."""
from fractions import Fraction as Q
from math import atan, isqrt, pi, sin, sqrt
from cmath import exp

BAD = (3, -2, -1)
GOOD = ((2, -3, 1), (2, 1, -3))
WEIGHTS = ((Q(5, 7), Q(0), Q(2, 7)), (Q(1, 2), Q(1, 2), Q(0)))
MODES = range(3)


def deposits(g):
    return tuple(tuple(BAD[m] - g[(m+s) % 3] for m in MODES) for s in MODES)


def columns(d, L):
    # One column per (shift, spent energy) and one row per (input level, mode).
    return [tuple(3*(t-a)+m for m, a in enumerate(shift) if 0 <= t-a <= L)
            for shift in d for t in range(L+7)]


def sums(values, cols, size):
    z = [0]*size
    for x, col in zip(values, cols):
        for j in col:
            z[j] += x
    return z


def triples(z):
    return [sum(z[j:j+3]) for j in range(0, len(z), 3)]


def candidate(cols, size):
    # Floating point search only. The integer certificate verifies both sides.
    q = [1/len(cols)]*len(cols)
    for _ in range(10000):
        F = list(map(sqrt, sums(q, cols, size)))
        A = triples(F)
        value = sum(x*x for x in A)/9
        coeff = [A[j//3]/(9*f) for j, f in enumerate(F)]
        bound = [sum(coeff[j] for j in col) for col in cols]
        if max(bound)-value < 1.e-10:
            break
        v = [x*b*b for x, b in zip(q, bound)]
        total = sum(v)
        q = [x/total for x in v]
    q_int = [max(1, round(x*10**24)) for x in q]
    u_int = [max(1, round(f/A[j//3]*10**15)) for j, f in enumerate(F)]
    return q_int, u_int


def certificate(d, L):
    cols = columns(d, L)
    size = 3*(L+1)
    q, u = candidate(cols, size)
    z = sums(q, cols, size)
    scale = 10**12
    # Integer square roots round down. No floating point enters the bounds.
    B = [isqrt(x*scale**2) for x in z]
    A = triples(B)
    lower = Q(sum(x*x for x in A), 9*scale**2*sum(q))
    row_totals = triples(u)
    dual = [Q(row_totals[j//3], 9*b) for j, b in enumerate(u)]
    upper = max(sum(dual[j] for j in col) for col in cols)
    assert 0 <= lower <= upper <= 1 and upper-lower < Q(1, 10**8)
    return lower, upper, q, z


def check_sites(i, d, L, data):
    # Explicit amplitudes in the original list basis for both faulty offsets.
    lower, upper, q, z = data
    F = list(map(sqrt, z))
    a = triples(F)
    norm = sqrt(sum(x*x for x in a))
    alpha = 3*atan(1/(3*sqrt(3)))
    theta = (1-2*i)*(pi-alpha)
    images = {}
    seen = set()
    for b in (1, 2):
        for m in MODES:
            for r in range(L+1):
                image = {}
                for s in MODES:
                    k = (m+s) % 3
                    t = r+d[s][m]
                    if t < 0:
                        continue
                    assert r+BAD[m] == t+GOOD[i][k]
                    key = k, b, s, t
                    assert key not in seen
                    seen.add(key)
                    image[key] = sqrt(q[s*(L+7)+t])/F[3*r+m]
                assert abs(sum(x*x for x in image.values())-1) < 1.e-12
                images[b, m, r] = image
    for b in (1, 2):
        for j in MODES:
            amp = {}
            for m in MODES:
                for r in range(L+1):
                    for (k, tag, s, t), x in images[b, m, r].items():
                        phase = exp(1j*j*(2*pi*(m-k)+alpha-theta)/3)
                        key = tag, s, t
                        amp[key] = amp.get(key, 0j)+phase*x*a[r]/(3*norm)
            P = sum(abs(x)**2 for x in amp.values())
            assert float(lower)-1.e-12 <= P <= float(upper)+1.e-12


def check_mode(g, L):
    # Use a nonuniform coherent launch to cross-check the mode incidence formula.
    d = deposits(g)
    a = [r+1 for r in range(L+1)]
    D = [[sum(t == r+x for x in d[0]) for r in range(L+1)] for t in range(L+7)]
    predicted = sum(sum(x*y for x, y in zip(row, a))**2 for row in D)
    # Invalid target branches exit by a different shift. The spectator carries m.
    seen, amp = set(), {}
    for m in MODES:
        for r, x in enumerate(a):
            s = next(s for s in MODES if r+d[s][m] >= 0)
            k, t = (m+s) % 3, r+d[s][m]
            assert t+g[k] == r+BAD[m]
            assert (k, s, t) not in seen
            seen.add((k, s, t))
            if m == k:
                amp[s, t] = amp.get((s, t), 0)+x
    assert sum(v*v for v in amp.values()) == predicted
    # D transposed applied to a nonnegative spent vector equals sum_m F_m.
    b = list(range(1, L+8))
    q = [x*x for x in b]+[0]*(2*len(b))
    z = sums(q, columns(d, L), 3*(L+1))
    assert triples(list(map(isqrt, z))) == [sum(x*y for x, y in zip(col, b))
                                              for col in zip(*D)]


def show(lo, hi):
    scale = 10**8
    left, right = int(lo*scale), -((-hi*scale)//1)
    assert Q(left, scale) <= lo <= hi <= Q(right, scale)
    return f'[{left/scale:.8f}, {right/scale:.8f}]'


def projection(d, weights):
    h = [sum(w*row[m] for w, row in zip(weights, d)) for m in MODES]
    norm2 = sum(x*x for x in h)
    assert sum(weights) == 1 and min(weights) >= 0
    for row in d:
        assert sum(x*y for x, y in zip(h, row)) >= norm2
    return norm2


def sine_loss(d, weights, L):
    n = L-9
    f = [0.0]*(L+7)
    for j in range(1, n+1):
        f[j+5] = sqrt(2/(n+1))*sin(pi*j/(n+1))
    q = [float(w)*x*x for w in weights for x in f]
    z = sums(q, columns(d, L), 3*(L+1))
    assert abs(sum(z)-3) < 1.e-10
    F = list(map(sqrt, z))
    diff = sum((F[3*r+m]-F[3*r+(m+1) % 3])**2
               for m in MODES for r in range(L+1))
    return L*L*diff/9


def main():
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    cases = [0, 1, 2, 3, 4, 5, 6, 9, 12]
    results = []
    for i, g in enumerate(GOOD):
        d = deposits(g)
        results.append({L: certificate(d, L) for L in cases})
        for L in cases:
            check_sites(i, d, L, results[i][L])
            check_mode(g, L)
    print('Exact rational bounds with endpoints rounded outwards')
    print('Width   Matching                   Opposite')
    for L in cases:
        print(f'{L:5d}  ', *(show(*res[L][:2]) for res in results))
    plus, minus = results
    for L in (4, 6):
        assert plus[L][0] > minus[L][1]
    assert minus[5][0] > plus[5][1]
    assert minus[1][0] <= Q(5, 9) <= minus[1][1]
    print('Checked the launch isometries and all six site probabilities at each width.')
    print('Checked the coherent target amplitudes and the transposed incidence matrix.')
    print('Sine trial, scaled losses at widths 256, 1024 and 4096, then limit')
    for i, g in enumerate(GOOD):
        d = deposits(g)
        for w in (WEIGHTS[i], (1, 0, 0)):
            n2 = projection(d, w) if w == WEIGHTS[i] else sum(x*x for x in d[0])
            limit = pi*pi*float(n2)/3
            trials = [sine_loss(d, w, L) for L in (256, 1024, 4096)]
            assert abs(trials[-1]/limit-1) < .01
            print(('Matching', 'Opposite')[i], 'site' if w == WEIGHTS[i] else 'mode',
                  *(f'{x:.6f}' for x in [*trials, limit]))


if __name__ == '__main__':
    main()
