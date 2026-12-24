"""R98 Shift. Standard library, exact rational checks plus numerical DFT."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import ceil, log, pi
from cmath import exp

if not __debug__:
    raise RuntimeError("Run without -O")


def baseline(p, e):
    n = len(p)
    return [sum(p[i]*e[(i+j) % n] for i in range(n)) for j in range(n)]


def paired(p, q, e):
    n = len(p)
    return [sum(p[i]*q[k]*e[(i+k+j) % n]
                for i, k in product(range(n), repeat=2)) for j in range(n)]


def fourier(v, reverse=False):
    n = len(v)
    w = exp((2j if reverse else -2j)*pi/n)
    return [sum(x*w**(k*j) for j, x in enumerate(v))/(n if reverse else 1) for k in range(n)]


def swap(p, i):
    z = list(p)
    z[i], z[i+1] = z[i+1], z[i]
    return z


def integrate(d, mean):
    z = [F(0)]
    for value in d:
        z.append(z[-1]+value)
    return [v-sum(z)/len(z)+mean for v in z]


def adjacent(p, e):
    n = len(p)
    b = baseline(p, e)
    pairs = [p]+[swap(p, i) for i in range(n-1)]
    controls = [baseline(x, e) for x in pairs]
    q, anchor = next((x, v) for x, v in zip(pairs, controls) if max(v) > min(v))
    k = max(range(n-1), key=lambda j: abs(anchor[j+1]-anchor[j]))
    c = paired(p, q, e)
    d = [(paired(swap(p, i), q, e)[(k-i) % n]-c[(k-i) % n]) /
         (anchor[k]-anchor[k+1]) for i in range(n-1)]
    pr = integrate(d, F(1, n))
    assert pr == p
    m = max(range(n-1), key=lambda j: abs(pr[j+1]-pr[j]))
    d = [(controls[m+1][(i-m) % n]-b[(i-m) % n])/(pr[m]-pr[m+1])
         for i in range(n-1)]
    assert integrate(d, sum(b)/n) == e


p = [F(i, 10) for i in (6, 3, 1)]
e = [F(i, 10) for i in (8, 2, 5)]
for scale in range(65, 136):
    t = F(scale, 100)
    r = [F(1, 3)+t*(v-F(1, 3)) for v in p]
    f = [F(1, 2)+(v-F(1, 2))/t for v in e]
    for perm in permutations(range(3)):
        assert sum(p[i]*e[j] for i, j in enumerate(perm)) == sum(r[i]*f[j] for i, j in enumerate(perm))
    b, c = baseline(r, f), paired(r, r, f)
    assert sum(b) == sum(c)
    denom = sum((b[i]-b[(i+1) % 3])**2 for i in range(3))
    assert [(2*sum(b[(i+j) % 3]*c[j]-b[j]*b[(j+1) % 3] for j in range(3)))/denom
            for i in range(3)] == r
    bh, ch = fourier(b), fourier(c)
    pr = fourier([ch[-j]/bh[-j] for j in range(3)], True)
    er = fourier([bh[j]**2/ch[j] for j in range(3)], True)
    assert max(abs(x-y) for x, y in zip(pr+er, r+f)) < 1e-12
    adjacent(r, f)
    if scale in (100, 130):
        print(f"scale {t}, b =", *b, ", c =", *c)
print("PASS 71 scales, all single permutations, DFT recovery, sum controls and swap recovery")
print("Six settings, error 0.0094, simultaneous 99% Hoeffding sufficient trials per setting",
      ceil(log(1200)/(2*.0094**2)))

u = [F(i, 10) for i in (4, 1, 4, 1)]
v = [F(i, 10) for i in (8, 5, 2, 5)]
assert baseline(u, v) == paired(u, u, v) == [F(1, 2)]*4
adjacent(u, v)
print("PASS singular four-tag example, adjacent swaps recover both")
for n in range(2, 10):
    for i in range(n):
        x = [F(1+(k == i), n+1) for k in range(n)]
        y = [F((k+i) % n, n-1) for k in range(n)]
        adjacent(x, y)
print("PASS exact adjacent-swap inversion on 44 further examples for n=2..9")


def reversible(table):
    n = len(table)
    assert all(sum(row.count(i) for row in table) == n for i in range(n))


def sign_alias(x, y, gate, other, all_outputs):
    n = len(x)
    reversible(gate)
    reversible(other)
    r = [F(2, n)-z for z in x]
    f = [2*sum(y)/n-z for z in y]
    assert min(r+f) >= 0 and max(r+f) <= 1
    output = permutations(range(n)) if all_outputs else [tuple(range(n))]
    # Verify the necessary and sufficient response-table identity for all
    # input permutations at once, plus a direct test of one input pair.
    for perm in output:
        T = [[y[perm[k]] for k in row] for row in gate]
        S = [[f[perm[k]] for k in row] for row in other]
        row = [sum(z)/n for z in T]
        col = [sum(z)/n for z in zip(*T)]
        mu = sum(y)/n
        assert any(T[i][j] != row[i]+col[j]-mu for i,j in product(range(n), repeat=2))
        for i, j in product(range(n), repeat=2):
            assert S[i][j] == T[i][j]-2*(row[i]+col[j]-2*mu)
        assert sum(x[i]*x[-j]*T[i][j]-r[i]*r[-j]*S[i][j]
                   for i, j in product(range(n), repeat=2)) == 0


G = [[(i+j) % 3 for i in range(3)] for j in range(3)]
sign_alias(p, e, G, [[(1-v) % 3 for v in row] for row in G], False)
for n in (2, 4, 6):
    G = [[i ^ (j % 2) for j in range(n)] for i in range(n)]
    sign_alias([F(1+(i == 0), n+1) for i in range(n)],
               [F(i, n-1) for i in range(n)], G, [[v ^ 1 for v in row] for row in G], True)
print("PASS sign ambiguity for three tags with fixed output and even n=2,4,6 with all output permutations")


# Exhaust all balanced second-output tables on three tags. For the centered
# detector (1,-1,0) up to scale, the reflected candidate table is uniquely
# determined by the row and column means, since detector values are distinct.
tested = informative = aliases = 0
for first in combinations(range(9), 3):
    for second in combinations([i for i in range(9) if i not in first], 3):
        a = [int(i in first)-int(i in second) for i in range(9)]
        rc = [sum(a[3*(i//3):3*(i//3)+3])+sum(a[i%3::3]) for i in range(9)]
        tested += 1
        if all(3*a[i] == rc[i] for i in range(9)):
            continue
        informative += 1
        reflected = [2*rc[i]-3*a[i] for i in range(9)]
        if sorted(reflected) == [-3]*3+[0]*3+[3]*3:
            aliases += 1
            candidate = [v//3 for v in reflected]
            # Some output permutation must violate the needed sign identity.
            assert any(any(3*(f[a[i]]+f[candidate[i]]) !=
                           2*(sum(f[v] for v in a[3*(i//3):3*(i//3)+3])+
                              sum(f[v] for v in a[i%3::3]))
                           for i in range(9)) for f in permutations((-1, 0, 1)))
assert tested == 1680 and 0 < aliases < informative
print(f"Three tags, {tested} balanced output tables, {informative} informative, "
      f"{aliases} fixed-detector sign aliases, zero survive all output permutations")
