import itertools
from collections import Counter
import sympy as s

if not __debug__:
    raise RuntimeError("Run with Python assertions enabled")
I = s.eye(16)
r = s.sqrt
Q = s.Rational
edges = ("12", "34", "13", "14", "23", "24")


def swap(pair):
    i, j = (int(k)-1 for k in pair)
    mat = s.zeros(16)
    for col, s0 in enumerate(itertools.product([0, 1], repeat=4)):
        t = list(s0)
        t[i], t[j] = t[j], t[i]
        mat[8*t[0]+4*t[1]+2*t[2]+t[3], col] = 1
    return mat


def expand(mat):
    return mat.applyfunc(s.expand)


P = [swap(pair) for pair in edges]
d1, d2, d3, d4 = [I[:, i] for i in (8, 4, 2, 1)]
A, B, Z = (d1-d2)/r(2), (d3-d4)/r(2), (d1+d2-d3-d4)/2
one = s.Matrix.hstack(A, B, Z)
up, l, h, dn = [s.eye(4)[:, i] for i in range(4)]
sing, trip = (l-h)/r(2), (l+h)/r(2)
kron = s.kronecker_product
SS = kron(sing, sing)
RR = (kron(up, dn) + kron(dn, up) - kron(trip, trip))/r(3)
zero = s.Matrix.hstack(SS, RR)
assert one.T*one == s.eye(3)
assert zero.T*zero == s.eye(2)

weights = s.symbols("a b c d e f", real=True)
a, b, c, d, e, f = weights
H = sum((w*p for w, p in zip(weights, P)), s.zeros(16))
L = expand(one.T*(sum(weights)*I-H)*one)
D = expand(zero.T*H*zero)
assert expand((sum(weights)*I-H)*one-one*L).is_zero_matrix
assert expand(H*zero-zero*D).is_zero_matrix

k = c+d+e+f
u = (-c+d+e-f)/2
v = (c+d-e-f)/r(2)
w = (-c+d-e+f)/r(2)
assert expand(L-s.Matrix([[2*a+k/2, u, v], [u, 2*b+k/2, w], [v, w, k]])).is_zero_matrix
assert expand(D-s.Matrix([[-a-b+k/2, r(3)*u], [r(3)*u, a+b-k/2]])).is_zero_matrix
print("PASS symbolic four-spin blocks for six arbitrary real couplings")


def spectral(M):
    values = list(M.eigenvals())
    out = {}
    total = s.zeros(3)
    for x in values:
        proj = s.eye(3)
        for y in values:
            if x != y:
                proj = proj*(M-y*s.eye(3))/(x-y)
        proj = proj.applyfunc(s.radsimp).applyfunc(s.expand)
        assert expand((M-x*s.eye(3))*proj).is_zero_matrix
        total += proj
        if proj[1, 2]:
            out[x] = proj[1, 2]
    assert expand(total-s.eye(3)).is_zero_matrix
    return out


def summary(bits):
    subs = dict(zip(weights, bits))
    spec = spectral(L.subs(subs))
    # F(t) = sum of amount * sin^2(frequency*t)
    terms = Counter()
    for (x, p), (y, q0) in itertools.combinations(spec.items(), 2):
        terms[s.simplify(abs(x-y)/2)] -= 4*p*q0
    terms = {freq: s.simplify(t) for freq, t in terms.items() if t}
    ceiling = s.simplify(sum(abs(x) for x in spec.values())**2)
    # Three nonzero spectral terms require checking phase alignment.
    if len(spec) > 2:
        assert all(x.is_integer for x in spec)
        assert s.simplify(sum((-1)**x*p for x, p in spec.items())**2) == ceiling
    V = D.subs(subs)
    ratio = V[0, 1]**2
    omega2 = ratio + V[0, 0]**2
    assert V*V == omega2*s.eye(2)
    leak = {} if not ratio else {r(omega2): ratio/omega2}
    first_match = L[1, 1].subs(subs) == L[2, 2].subs(subs)
    if first_match:
        assert not spec
    return terms, leak, ceiling, first_match


def classify(bits):
    # Complement if edge 34 is present. Then quotient by 1<->2, 3<->4.
    a0, b0, *cross = bits if not bits[1] else tuple(1-t for t in bits)
    assert not b0
    k0 = sum(cross)
    if k0 != 2:
        return str(k0), a0
    c0, d0, e0, f0 = cross
    if c0*d0 + e0*f0:
        return "2row", a0
    if c0*e0 + d0*f0:
        return "2column", a0
    return "2match", a0


half, q, m = Q(1, 2), Q(1, 4), Q(8, 9)
F1 = {1: half}
F2 = {Q(3, 2): m}
F3 = {half: Q(2, 3), 1: -Q(1, 6), Q(3, 2): Q(2, 9)}
F4 = {r(2): q}
leak1 = {1: Q(3, 4)}
# F polynomial, 1-K polynomial, sup F, max min(F,K).
table = {
    ("1", 0): (F1, leak1, half, Q(2,5)),
    ("1", 1): (F3, leak1, m, m),
    ("3", 0): (F4, {r(3): q}, q, q),
    ("3", 1): (F1, leak1, half, Q(2,5)),
    ("2match", 0): ({}, {2: Q(3,4)}, 0, 0),
    ("2match", 1): ({}, {r(3): 1}, 0, 0),
}
for i in (0, 1):
    for label in ("0", "2row", "4"):
        table[label, i] = ({}, {}, 0, 0)
    table["2column", i] = (F2, {}, m, m)

# Convert the three frequencies to the cubic in cos(t) in the paper.
X = s.Symbol("X", real=True)
wave = sum(h*(1-s.chebyshevt(2*g, X))/2 for g, h in F3.items())
assert s.expand(wave-(5+3*X**2-8*X**3)/18) == 0
assert s.expand(18*(m-wave)-(1+X)*(8*X**2-11*X+11)) == 0
for transfer, loss, ceiling, joint in table.values():
    if transfer == F1:
        assert loss == leak1 and joint == Q(2,5)
        assert Q(4,5)*transfer[1] == 1-Q(4,5)*loss[1] == joint
    elif transfer == F3:
        assert loss == leak1 and wave.subs(X, -1) == joint == ceiling
    else:
        assert joint == ceiling and 1-sum(loss.values()) >= joint
print("PASS cubic identity and simultaneous score checks")

rows, maximum, balanced = Counter(), Counter(), Counter()
matches = 0
for bits in itertools.product((0, 1), repeat=6):
    key = classify(bits)
    F, leak, cap, same = summary(bits)
    matches += int(same)
    assert (F, leak, cap) == table[key][:3], (bits, key, F, leak, cap)
    rows[key] += 1
    maximum[cap] += 1
    balanced[table[key][3]] += 1
print("PASS 64 labelled graphs, all spectral transfer and singlet-return coefficients")
print("cross a graphs sup F, max min(F,K)")
for key in sorted(rows):
    print(key[0], key[1], rows[key], *table[key][2:])
print("equal B,Z first moment", matches)
print("sup F counts", dict(maximum))
print("max min(F,K) counts", dict(balanced))

# Equal columns within each blank site: detuned two-level transfer.
det = b-(c+d)/2
coupling = r(2)*(d-c)
ident = {e: c, f: d}
block = L.subs(ident)[1:,1:]
centered = expand(block - block.trace()*s.eye(2)/2)
assert expand(centered-s.Matrix([[det, coupling], [coupling, -det]])).is_zero_matrix
assert expand(D.subs(ident))[0, 1] == 0
print("PASS two-level detuning and singlet preservation for repeated rows")

# A positive incommensurate exception to the equal-row restriction.
h0, u0 = r(Q(3,10)), r(Q(7,30))
w0 = -2*h0/3
system = [b-1, a-b-h0, k-4*b, u-u0, v-u0, w-w0]
point = s.solve(system, weights, dict=True)[0]
assert all(val.is_positive for val in point.values())
R = s.Matrix([[1, 0, 0], [0, 1, 1], [0, 1, -1]])*s.diag(1, 1/r(2), 1/r(2))
J = expand(R.T*L.subs(point)*R)
centered = expand(J-J[2,2]*s.eye(3))
assert expand(centered**2-s.diag(1,1,0)).is_zero_matrix
assert expand(D.subs(point)**2-s.eye(2)).is_zero_matrix
assert expand(R*s.diag(-1,-1,1)*R.T)[1,2] == -1
print("PASS positive irrational example at t=pi, singlet returns and B goes to Z up to phase")
