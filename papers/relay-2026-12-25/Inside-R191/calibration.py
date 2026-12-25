"""R191. Exact checks for mode count, rotated inputs and physical anchors."""
from fractions import Fraction as Q
from math import prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


# A state is a pair of real two-vectors, its real and imaginary parts.
# These example Hamiltonians are real, even when their launch amplitudes are not.
def apply(matrix, state):
    return tuple(tuple(a*x + b*y for a, b in matrix) for x, y in state)


def product(L, R):
    return tuple(tuple(a*x + b*y for x, y in zip(*R)) for a, b in L)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def amplitude(x, y):
    a, b = x
    c, d = y
    return dot(a, c)+dot(b, d), dot(a, d)-dot(b, c)


def norm2(x):
    return amplitude(x, x)[0]


def transition(first, second):
    output = apply(second, apply(first, start))
    amp = amplitude(end, output)
    return Q(dot(amp, amp), norm2(output)*norm2(end))


def mean(z, M):
    v, imag = amplitude(z, apply(M, z))
    assert imag == 0
    return Q(v, norm2(z))


def eye_shift(H, scale, offset):
    return tuple(tuple(scale*x + offset*(i == j) for j, x in enumerate(row))
                 for i, row in enumerate(H))


def observable(U):
    return eye_shift(U, -GAP/2, Q(25, 8))


def inverse_response(H, z, s):
    (a, b), (c, d) = eye_shift(H, 1, -s)
    determinant = a*d-b*c
    assert determinant
    return mean(z, ((d, -b), (-c, a)))/determinant


def fixture(i, j, f):
    a, b, c, d = 2+i+j, 3-i, 1+i, -10-i-j
    assert a*d-b*c and c*f+d
    return (a*f+b)/(c*f+d)


def projector(q):
    a, b = q
    # Only real rays, possibly times a global complex phase, are projected here.
    assert a[0]*b[1] == a[1]*b[0]
    return tuple(tuple(Q(a[i]*a[j]+b[i]*b[j], norm2(q)) for j in range(2))
                 for i in range(2))


def split_squared(U, q, eta, sign, offset, gain):
    # Opposite sign perturbations plus an arbitrary change of energy origin.
    X = observable(U)
    P = projector(q)
    M = tuple(tuple(X[i][j]+sign*eta*P[i][j] for j in range(2)) for i in range(2))
    (a, b), (c, d) = eye_shift(M, gain, offset)
    return (a-d)**2 + 4*b*c


def contrast(U, q, eta, gain):
    plus = split_squared(U, q, eta, 1, 117, gain)
    minus = split_squared(U, q, eta, -1, -23, gain)
    value = (minus-plus)/(minus+plus)
    assert value == 2*eta*GAP*mean(q, U)/(eta**2+GAP**2)
    return value


def guaranteed(c, rho):
    assert 0 <= rho < 1 and abs(c) <= 1
    return max(Q(0), (abs(c)-rho)/(1-rho*abs(c)))


GAP = Q(15, 4)
A = ((1, 0), (0, -1))
B = ((Q(119, 169), Q(120, 169)), (Q(120, 169), -Q(119, 169)))
copyB = product(A, product(B, A))
start = ((1, 0), (-1, 0))     # V(2,-1)
end = ((1, -1), (-1, 1))      # V(3+i,-2)
assert mean(start, projector(end)) == Q(1, 2)
grid = [(t, u) for t in range(5) for u in range(5-t)]
count = 0
for j, U in enumerate((A, B)):
    X = observable(U)
    alt = observable(copyB if j else U)
    for i, (t, u) in enumerate(grid):
        z = ((1+t-u, 1+2*t), (t+u, 2*u))
        rotated = apply(A, z) if j else z
        assert norm2(z) == norm2(rotated)
        for s in range(6, 11):
            response = fixture(i, j, inverse_response(X, z, s))
            other = fixture(i, j, inverse_response(alt, rotated, s))
            assert response == other
            count += 1
assert count == 150
print(count, "R190 separate readings agree after the hidden change of basis.")

first = transition(A, B)
second = transition(B, A)
assert (first, second) == (Q(1, 57122), Q(57121, 57122))
assert (transition(A, copyB), transition(copyB, A)) == (second, first)
print("A then B, B then A:", first, second, "and the rotated explanation swaps them.")

ca = contrast(B, start, GAP, Q(2, 5))
cr = contrast(B, end, GAP, Q(17, 6))
assert (ca, cr) == (Q(119, 169), Q(-120, 169))
assert ca**2 + cr**2 == 1 and Q(1, 2)+ca*cr == first
assert contrast(copyB, end, GAP, 1) == -cr
assert contrast(copyB, apply(A, end), GAP, 1) == cr
print("Physical anchor contrasts:", ca, cr, "sum of squares", ca**2+cr**2)
for rho in [Q(0), Q(1, 1000), Q(1, 100), Q(1, 20)]:
    bound = Q(1, 2)-guaranteed(ca, rho)*guaranteed(cr, rho)
    print("Relative squared-splitting radius %s, upper bound %.9f (rounded)." %
          (rho, float(bound)))
    if rho == Q(1, 100):
        assert bound < Q(712, 100000)
        assert bound+Q(1, 2000) < Q(8, 1000)
        assert bound+Q(3, 2000) < Q(9, 1000)

# Check both orders and the anchor equations for independent scale factors.
tests = 0
for j in range(-19, 20):
    t = Q(j, 20)
    a, b = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    U = ((a, b), (b, -a))
    u, v = mean(start, U), mean(end, U)
    assert u*u+v*v == 1
    assert transition(A, U) == Q(1, 2)+u*v
    assert transition(U, A) == Q(1, 2)-u*v
    for p in [Q(1, 10), Q(4, 5), GAP, Q(7), Q(91, 3)]:
        for q in [Q(1, 4), GAP, Q(23)]:
            x, y = contrast(U, start, p, 3), contrast(U, end, q, Q(1, 11))
            assert x*x+y*y <= 1
            assert abs(x*y) <= abs(u*v)
            assert (x*y == 0 and u*v == 0) or x*y*u*v > 0
            tests += 1
print(tests, "independently scaled physical anchor pairs checked.")


def response(levels, weights, s):
    return sum(p/(x-s) for x, p in zip(levels, weights))


def replace_atom(x, locations, samples):
    assert x < locations[0]
    assert all(a < s < b for a, b, s in zip(locations, locations[1:], samples))
    scale = -prod(x-y for y in locations)/prod(x-s for s in samples)
    weights = [scale*prod(y-s for s in samples) /
               ((y-x)*prod(y-other for other in locations if other != y))
               for y in locations]
    assert scale > 0 and min(weights) > 0 and sum(weights) == 1
    for s in samples:
        assert response(locations, weights, s) == 1/(x-s)
    return weights


def split_det(samples, readings):
    assert len(samples) == len(readings) == 6
    (a, b, c), (d, e, f), (g, h, i) = [
        [(readings[j]-readings[k])/(samples[j]-samples[k]) for k in range(3, 6)]
        for j in range(3)]
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)


samples = list(map(Q, range(6, 11)))
held_out = Q(11)
six = samples + [held_out]
levels = [Q(5, 4), Q(5)]
eps = Q(1, 10**8)
locations = [Q(11, 2)] + [s+eps for s in samples]
left, right = [replace_atom(x, locations, samples) for x in levels]
tail = max(1-left[0], 1-right[0])
assert 16*tail < Q(1, 1000)**2
count = 0
for j, U in enumerate((A, B)):
    for i, (t, u) in enumerate(grid):
        z = ((1+t-u, 1+2*t), (t+u, 2*u))
        p = (1+mean(z, U))/2
        assert 0 < p < 1
        w = [p*a+(1-p)*b for a, b in zip(left, right)]
        base = [fixture(i, j, inverse_response(observable(U), z, s)) for s in six]
        alt = [fixture(i, j, response(locations, w, s)) for s in six]
        assert base[:-1] == alt[:-1] and base[-1] != alt[-1]
        assert split_det(six, base) == 0 and split_det(six, alt) != 0
        count += len(samples)
assert count == 150
print(count, "readings agree for a twelve-state realization. All 30 sixth readings differ.")
print("Max tail %.9g (rounded). Each order is within 0.001 of 1/2." % float(tail))

# An alternative fitted to all six evades the test when the gap is uncontrolled.
locations6 = [locations[0]] + [s+eps for s in six]
l6, r6 = [replace_atom(x, locations6, six) for x in levels]
fake = [fixture(0, 0, response(locations6, [(a+b)/2 for a, b in zip(l6, r6)], s))
        for s in six]
assert split_det(six, fake) == 0

# With the gap certified, three positive atoms give nonzero determinant.
for extra in [Q(-27), Q(21, 4), Q(12)]:
    vals = [response(levels+[extra], [Q(1, 3)]*3, s) for s in six]
    assert split_det(six, vals) > 0
    assert split_det(six, [fixture(0, 0, v) for v in vals]) != 0
print("Gap check passed for 3 three-level alternatives. Refitting across a broken gap defeats it.")
