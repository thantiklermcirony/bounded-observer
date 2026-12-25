"""Finite synthetic scattering experiment. Exact charges, numerical phase check."""
from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import isqrt, pi, sin, sqrt


if not __debug__:
    raise RuntimeError("Enable assertions.")

# Squared rest labels, then momentum -> ground energy. No fitted gain is
# supplied to the line scan, the mechanical scan or the stop battery.
lines = (80, 96, 112, 128, 144, 160, 192, 256)
ground = {0: 8, 6: 10, 15: 17}
states = (-6, 0, 6)
dirs = (1, -1)
probes = (2, 4, 6)


def unique(seq):
    x, = seq
    return x


def absorb(p, right, left, b, change_clock=False):
    # Free labels A = ground + incoming rays, B = excited + vacuum.
    # Compare E_B^2, with positive energies and the exact recoil momentum.
    k = p + right - left
    e = ground[abs(p)] + right + left
    z = b + k*k
    if change_clock and b == 144 and abs(k) == 9:
        z = 16**2  # a different energy at these two excited modes
    return e > 0 and e*e == z


def line(p, s, q, change_clock=False):
    r, l = (q, 0) if s == 1 else (0, q)
    return unique(b for b in lines if absorb(p, r, l, b, change_clock))


def scan(change_clock=False):
    out = {}
    for s in dirs:
        rest = {line(0, s, q, change_clock): q for q in (1, 2, 3, 4, 5, 6, 8, 12)}
        assert len(rest) == len(lines)
        for p, q in product(states, probes):
            out[p, s, q] = rest[line(p, s, q, change_clock)]
    return out


cal = scan()
assert cal == scan(True)
gain = {}
print("Synthetic calibration | input 2,4,6 | rest readings | gain at 2")
for p, s in product(states, dirs):
    a, b, c = (cal[p, s, q] for q in probes)
    gain[p, s] = F(a, 2)
    assert b == 2*a and c == a+b
    print(f"p={p:2} {'R' if s == 1 else 'L'} | {a:2} {b:2} {c:2} | {gain[p,s]}")


def elastic(p, u, v, table):
    # Signed transfers. Positive amounts enter, negative ones leave.
    k = p + u - v
    ein = table[abs(p)] + max(0, u) + max(0, v)
    eout = table[abs(k)] + max(0, -u) + max(0, -v)
    assert p + max(0, u) - max(0, v) == k + max(0, -u) - max(0, -v)
    return ein == eout


def stop(k, table):
    # The support has energy 20 at both -k/2 and k/2.
    assert k - F(k, 2) == F(k, 2)
    return unique(n for n in range(13) if table[abs(k)]+20 == table[0]+20+n)


def translated(p, s, x):
    return cal[p, s, abs(x)] * (1 if x > 0 else -1)


def compare(table, show):
    costs, missed = {}, []
    for p, j in product(states, repeat=2):
        if p == j:
            continue
        # Look for a momentum-selected exchange, then a fresh trial from rest.
        u, v = unique((u, v) for u in range(-6, 7) for v in range(-6, 7)
                      if p+u-v == j and elastic(p, u, v, table))
        a, b = translated(p, 1, u), translated(p, -1, v)
        k = a-b
        if not elastic(0, a, b, table):
            missed.append((p, j, k, stop(k, table)))
            continue
        costs[p, j] = stop(k, table)
        assert costs[p, j] == a+b
        if j == 0:
            assert k == -p
        if show:
            print(f"{p:2} -> {j:2} | {u:2} {v:2} | {a:2} {b:2} | {k:3} | {costs[p,j]}")
    return costs, missed


print("Lab | transfers R L | rest replay R L | recoil | stop battery")
costs, missed = compare(ground, True)
assert not missed and all(costs[p, j] == costs[j, p] for p, j in costs)
K, C = costs[0, 6], costs[6, -6]
assert F(C, K) == 2 + gain[6, 1] + gain[6, -1] == F(9, 2)
print(f"C/K = {C}/{K}. Squared-distance ceiling = 4.")
retained, missed = compare({**ground, 15: 18}, False)
assert len(retained) == 4 and missed == [(-6, 6, 15, 10), (6, -6, -15, 10)]
print("Alternative ground E(+-15)=18. Four replays survive. Both opposite replays fail.")
print("Battery at independently prepared |k|=15 reads 10 in this alternative.")

# Separate two-ray experiment. An auxiliary line out of level 144 lets us
# compare candidate endpoints with the initial detector on a fresh run.
def auxiliary(k, s):
    e = isqrt(144+k*k)
    assert e*e == 144+k*k
    return unique(q for q in range(1, 13) if (e+q)**2 == 288+(k+s*q)**2)


def pairs(p, change=False):
    return [(r, l) for r, l in product(range(1, 5), repeat=2)
            if absorb(p, r, l, 144, change)]


rest_r, rest_l = unique(pairs(0))
clock = []
print("Two-ray line 144 | incoming | recoil | auxiliary R,L gains | phase R,L gains")
for p in states:
    for r, l in pairs(p):
        k = p+r-l
        aux = tuple(F(auxiliary(0, s), auxiliary(k, s)) for s in dirs)
        dr, dl = F(rest_r, r), F(rest_l, l)
        h = aux[0]/gain[p, 1]
        assert (12-8)**2-4*r*l == 8*12*(h-1)**2/h
        assert (dr*dl == 1) == (h == 1)
        print(f"{p:2} | {r} {l} | {k:2} | {aux[0]} {aux[1]} | {dr} {dl}")
        # Select using only the auxiliary right ray. The other direction
        # and both translated phase ratios are distinct comparisons.
        if aux[0] != gain[p, 1]:
            assert dr*dl == 2 and abs(k) == 5
            continue
        assert aux[1] == gain[p, -1] and (dr, dl) == aux
        t, x = 2*(dl+dr), 2*(dl-dr)  # reference duration 4
        assert r*(t-x) == l*(t+x) == 8
        if p:
            X = (dl-dr)/2
            assert k/X-p/X == 2*rest_r == 4
        clock.append((p, r, l, t, x))
assert [row[0] for row in clock] == list(states)
assert pairs(6, True) == [(1, 2)] and pairs(-6, True) == [(2, 1)]
print("Alternative excited E_144(+-9)=16. Same ground scans. Only unmatched moving pairs survive.")

# Verify the four-hand Fourier clock and full eight-state controlled history.
# The common free charge phase factors out of each resonant 2x2 block.
def adj(a):
    return [list(map(complex.conjugate, map(complex, col))) for col in zip(*a)]


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def close(a, b):
    assert len(a) == len(b) and all(len(x) == len(y) for x, y in zip(a, b))
    assert max(abs(x-y) for r, s in zip(a, b) for x, y in zip(r, s)) < 1e-12


S = [[sum((1j)**(n*(j-k-1)) for n in range(4))/4 for k in range(4)]
     for j in range(4)]
close(S, [[int(j == (k+1) % 4) for k in range(4)] for j in range(4)])
shift = [[S[j//2][k//2] * int(j % 2 == k % 2) for k in range(8)] for j in range(8)]
I = eye(2)
swap = [[0, 1], [1, 0]]
had = [[1/sqrt(2), 1/sqrt(2)], [1/sqrt(2), -1/sqrt(2)]]


def run(blocks):
    w = [[blocks[j//2][j % 2][k % 2] if j//2 == k//2 else 0 for k in range(8)]
         for j in range(8)]
    u = mul(mul(w, shift), adj(w))
    close(mul(adj(u), u), eye(8))
    history = eye(8)
    for _ in range(4):
        history = mul(u, history)
    close(history, eye(8))
    return [abs(mul(u, u)[j][0])**2 for j in (4, 5)]


close([run([I, swap, swap, I])], [[0, 1]])
close([run([I, I, I, I])], [[1, 0]])
for f, chi in product((0, pi/32, pi/16), (0, pi/2)):
    for p, r, l, t, x in clock:
        theta = f*(r*(t-x)+l*(t+x))+chi
        phase = [[exp(-1j*theta), 0], [0, 1]]
        prob = run([I, had, mul(had, mul(phase, had)), I])
        assert abs(prob[1]-sin(theta/2)**2) < 1e-12
print("Clock at hand 2. Swap, identity and 18 interference tests passed to 1e-12.")

# A different operation. Convert each R6 to R3 by storing the remainder.
def converter(q, j):
    if q == 6 and j < 4:
        return 3, j+1
    if q == 3 and j > 0:
        return 6, j-1
    return q, j


for q, j in product((3, 6), range(5)):
    z, k = converter(q, j)
    assert converter(z, k) == (q, j) and z+3*k == q+3*j  # E=P
j = 0
out = []
for _ in range(5):
    q, j = converter(6, j)
    out.append(q)
assert out == [3, 3, 3, 3, 6] and j == 4
print("Active R6 -> R3. Reservoir span 12. Five outputs", out)
