"""R352. Rational finite-wait intervals. Optional --regenerate uses NumPy."""
from fractions import Fraction as F
from math import comb, factorial, isqrt
from sys import argv

if not __debug__:
    raise RuntimeError("Assertions required.")

# Synthetic observations (not laboratory data), one row per positive wait.
# n, baseline returns at 0, 0->1, 1->0, setting returns at 0,
# joint returns at 0 with baseline first, then with setting first (n/2 each).
COUNTS = (
(1229000, 889978, 147780, 14323, 658980, 403388, 392931),
(545000, 127580, 303153, 3589, 2734, 34361, 20148),
(165000, 1488, 159498, 35460, 65341, 1483, 10638),
(49000, 561, 42566, 34606, 48107, 4399, 17113),
(13000, 1, 5018, 12986, 8700, 1141, 6063),
(3000, 319, 133, 2231, 137, 60, 837),
(1000, 507, 4, 249, 248, 4, 52),
(1000, 951, 5, 13, 932, 9, 0),
(1000, 869, 43, 9, 797, 3, 13),
(1000, 415, 352, 0, 125, 97, 0),
)

def regenerate():
    # Optional simulation of the retained table. Seeded NumPy 2.3.3.
    import numpy as np
    rng = np.random.default_rng(352812)
    a, b = 1/3, 2/3
    H = np.array([[0, 1j*a, b],[-1j*a, 0, b],[b, b, 0]])
    S = np.array([[0, 0, 1],[0, 0, 0],[1, 0, 0]])
    def evol(A, t):
        return np.eye(3)-1j*np.sin(t)*A+(np.cos(t)-1)*(A@A)
    for j, row in enumerate(COUNTS, 1):
        n = row[0]
        t = j*3/4
        U = evol(H, t)
        ret, forward, _ = rng.multinomial(n, abs(U[:, 0])**2)
        back = rng.binomial(n, abs(U[0, 1])**2)
        setting = rng.binomial(n, abs(evol(S, t)[0, 0])**2)
        A, B = evol(H, t/2), evol(S, t/2)
        first = rng.binomial(n//2, abs((B@A)[0, 0])**2)
        second = rng.binomial(n//2, abs((A@B)[0, 0])**2)
        assert tuple(map(int, (n, ret, forward, back, setting, first, second))) == row

def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))

r = len(COUNTS)
J = range(1, r+1)
N = [row[0] for row in COUNTS]
h = F(3, 4)
H2 = sum(F(1, j*j) for j in J)
u = [F(2*(-1)**(j-1)*factorial(r)**2, j*j*factorial(r-j)*factorial(r+j)) for j in J]
v = [(F(1, j*j)-H2)*a for j, a in enumerate(u, 1)]
one = [F((-1)**(j-1)*comb(r, j), j*j) for j in J]
for k in J:
    xx = [j**(2*k) for j in J]
    assert dot(u, xx) == int(k == 1) and dot(v, xx) == int(k == 2)
    assert dot(one, [j**(k+1) for j in J]) == int(k == 1)

def biases(step, bandwidth):
    prod = factorial(r)**2 * step**(2*r)
    def term(k):
        return F(bandwidth**(2*k), 2*factorial(2*k))
    return prod*term(r+1), prod*(H2/step**2*term(r+1)+term(r+2))

def up_sqrt(x, digits=12):
    scale = 10**digits
    y = isqrt(int(x*scale**2))
    z = F(y+1, scale)
    assert z*z >= x
    return z

def rounded(x, upper=False):
    y = -((-x*10**6)//1) if upper else (x*10**6)//1
    return ('-' if y < 0 else '') + f"{abs(y)//10**6}.{abs(y)%10**6:06d}"

# Six predeclared intervals, Hoeffding plus union. exp(6) > 400.
assert sum(F(6**k, factorial(k)) for k in range(18)) > 400

def report(name, weights, observations, scale, bias, truth, strata=1):
    centre = scale*dot(weights, observations)
    sq = scale**2 * strata * sum(a*a/n for a, n in zip(weights, N, strict=True))
    noise = up_sqrt(3*sq)
    radius = noise+bias
    lo, hi = centre-radius, centre+radius
    assert lo <= truth <= hi
    print(f"{name:3s} {float(centre):10.6f}   {rounded(bias, True)}  "
          f"{rounded(noise, True)}  [{rounded(lo)}, {rounded(hi, True)}]  {truth}")

for n, ret, f, g, s, x, y in COUNTS:
    assert n % 2 == 0 and min(ret, f, g, s, x, y) >= 0
    assert max(ret+f, g, s, 2*x, 2*y) <= n

if '--regenerate' in argv:
    regenerate()
base = [F(n-ret, n) for n, ret, *_ in COUNTS]
setting = [F(row[0]-row[4], row[0]) for row in COUNTS]
joint = [F(row[0]-row[5]-row[6], row[0]) for row in COUNTS]
wrong = [F(row[0]-2*row[5], row[0]) for row in COUNTS]
pool = [F(row[2]+row[3], row[0]) for row in COUNTS]
a, b = biases(h, 2)
c, _ = biases(h/2, 4)
print("Synthetic counts. Six simultaneous intervals, coverage at least 97% under the model.")
print("Wait nodes per curve:", r, "Total launches:", 4*sum(N))
print("     estimate     bias<=    shot<=      outward interval       true")
report('g0', u, base, 1/h**2, a, F(5, 9))
report('b0', v, base, -1/h**4, b, F(10, 81))
report('gs', u, setting, 1/h**2, a, F(1))
report('bs', v, setting, -1/h**4, b, F(1, 3))
report('c', u, joint, 4/h**2, c, F(26, 9))
report('Z', v, pool, 4/h**4, 8*b, F(8, 81), strata=2)
print("Invalid even fit on baseline-first data alone (illustration):",
      f"{float(4*dot(u, wrong)/h**2):.6f}")
