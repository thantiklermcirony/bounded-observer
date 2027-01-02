"""Collective phase readout after dephasing the sum, using integer bounds."""
from fractions import Fraction as Q
from hashlib import sha256
from math import factorial
from pathlib import Path
import re

here = Path(__file__).resolve().parent
prev = here.parent / 'Draft-R595'
if not prev.is_dir():
    prev = here.parents[1] / 'outputs' / 'Draft-R595'


def read(name, digest):
    text = (prev / name).read_text(encoding='utf8')
    assert sha256(text.encode('utf8')).hexdigest() == digest
    return text


fluid = read('fluid.txt', 'a3a76e5c31beaa11d63f4acfc25afecfc9d99586ab9e6be6b543b96b1e1a3c74')
spectrum = read('spectrum.txt', 'd15ec0dea42ece16b863e1842a0b9b776b43f506dbe3f198c31712c5824a604e')
spacing = Q('17.56406') / 10000  # x in millions per integer lattice step
rate = 10**6 * spacing
h = spacing / 320  # alpha minus the mean per integer lattice step
bounds = [(rate * int(a) / 10**32, rate * int(b) / 10**32)
          for a, b in re.findall(r'(?m)^Fluid .*\[(\d+),(\d+)\]$', fluid)]
theta = [(a + b) / 2 for a, b in bounds]
err = max((b - a) / 2 for a, b in bounds)
assert len(theta) == 6 and err < Q('1.5e-17')
assert all(bounds[i][1] < bounds[i + 1][0] for i in range(5))
populations = [[Q(s) for s in row.split()] for row in spectrum.splitlines()[-16:]]
nodes = [int(x / spacing) for x, w in populations]
weights = [int(w * 10**15) for x, w in populations]
assert all(x == spacing * n and w == Q(p, 10**15)
           for (x, w), n, p in zip(populations, nodes, weights, strict=True))
assert nodes[0] == 0 and min(weights) > 0 and max(nodes) == 10000
mass = sum(weights)
signed = sorted(nodes + [-n for n in nodes[1:]])
q = 131
assert len(set(n % q for n in signed)) == len(signed) == 31
assert min(b - a for a, b in zip(signed, signed[1:])) == 2
ceiling = Q(1, 6) + (bounds[-1][1] - bounds[0][0]) / 12
assert ceiling < Q('0.167124')
assert 19999 * spacing < 2 * Q('17.56404') < 20000 * spacing
print('Lattice gap 2. B = 1 contiguous-bin success <= %.10f' % float(ceiling))
print('Distinct single levels mod', q, len(set(n % q for n in signed)))


def atan_inv(d):
    s = sum(Q((-1)**j, (2*j + 1)*d**(2*j + 1)) for j in range(20))
    return s, s + Q(1, 41*d**41)


a, b = atan_inv(5)
c, d = atan_inv(239)
U = 10**20
pi = 314159265358979323846
assert Q(pi - 1, U) < 16*a - 4*d < 16*b - 4*c < Q(pi + 1, U)
assert Q(315, 100)**40 * U < factorial(40)
angles = [round(t * U) for t in theta]


def cos_bounds(x):
    assert abs(x) <= pi
    lo = hi = s = t = U
    for j in range(1, 20):
        den = U**2 * (2*j) * (2*j - 1)
        lo, hi = (-hi * x*x) // den, -(lo * x*x // den)
        s += lo
        t += hi
    return s - 10030, t + 10030


def product_bound(delta, k):
    left = right = 0
    for n, w in zip(nodes, weights):
        t = (k*n) % q
        x = delta*n + 2*pi*t // q
        m = (x + pi) // (2*pi)
        assert abs(m) <= 10
        lo, hi = cos_bounds(x - 2*pi*m)
        left += lo * w
        right += hi * w
    return max(abs(left), abs(right))


denom = mass * U
rows = []
for j in range(6):
    row = [product_bound(angles[i] - angles[j], k)
           for i in range(6) for k in range(q) if i != j or k]
    assert len(row) == 6*q - 1 and max(row) * 100 < 66 * denom
    rows.append(row)
print('Max absolute distinct alias overlap < 0.66')
for M in (7, 12, 20):
    failure = Q(max(sum(x**(2*M) for x in row) for row in rows), denom**(2*M))
    print('Cells %d, polar failure bound %.9g' % (M, float(failure)))
assert failure < Q('6.76e-8')
assert M * max(nodes) * err < Q('3e-12')
var, fourth = [sum(w * (h*n)**p for w, n in zip(weights, nodes)) / mass for p in (2, 4)]
print('Variance %.12g, fourth moment %.12g' % (float(var), float(fourth)))
assert var < Q('0.000603') and fourth < Q('8.02e-7')

purity = Q(2*weights[0]**2 + sum(w*w for w in weights[1:]), 2*mass**2)
s = Q(3, 2)
exponent = (s - 1) * (6*q*purity - 1) / (1 - s * Q('0.66')**2)
assert exponent < 54
assert Q(11, 4)**54 / s**(1024 - 785) < Q('1e-18')
print('Local 1024-cell elimination, ideal failure < 1e-18')


def check(N, M, alias_error, noise_norm, target):
    # C <= 504, |Lambda| <= 51041, |Lambda - 51034| <= 7.
    # Correct only the term linear in the sum over the M cells.
    noise = (1008*M*var/N
             + Q(51041**2, N**2)*(M*fourth + 3*M*(M-1)*var**2)
             + Q(7**2, N**2)*4*M*(N-M)*var**2)
    assert noise < noise_norm**2
    bound = (noise_norm + alias_error + M*max(nodes)*err)**2
    assert bound < target
    print('N = %d, M = %d, corrected total failure < %.8g' % (N, M, float(target)))


check(200000, 20, Q('0.00026'), Q('0.00943'), Q('0.000094'))
check(15431327, 20, Q('0.00026'), Q('0.000891'), Q('0.00000133'))
check(15431327, 1024, Q('1e-9'), Q('0.00727'), Q('0.000053'))
