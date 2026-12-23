"""R48 conditional locality checks. Python standard library, no downloads."""
from fractions import Fraction as F
from itertools import product
from math import sqrt, pi, isqrt

if not __debug__:
    raise SystemExit("Run without -O")
A, C = F("0.00080594"), F("0.00034124")
w = F(1,10**10)
# max y/H* on [1,2] at (2A/C)^(1/3), compare sixth powers
assert 1 < 2*A/C < 8 and (2*A/C)**2 < F("34.2")**6 * (3*A)**3
# Last two windows. exp(2w) <= 1/(1-2w).
assert (2*w/(1-2*w))**2 < F("5.91e-9")**2*(A+C)
print("Comoving reach <3.42e-9 per window, <5.91e-9 across the last two.")

def distance():
    # Decreasing 1/H*. Rational lower/upper endpoint sums via integer roots.
    m, scale = 65536, 10**14
    nums = [(int(A*10**8)*m**3 + int(C*10**8)*(m+i)**3)
            for i in range(m+1)]
    grid = [isqrt((scale**2*10**8*m**3)//v) for v in nums]
    lo = F(sum(grid[1:]),m*scale)
    hi = F(sum(grid[:-1])+m,m*scale)
    assert F("22.8104") < lo < hi < F("22.8107")
    print("Full interval in (%.8f, %.8f) in ruler units."%(float(lo)-1e-8,float(hi)+1e-8))
distance()

gap = 1-2*(F("1.13e-10")+F("9.6e-6"))
assert gap>0 and 1-gap**2 < (2*F(".5031")-1)**2
print("Minimum tag contrast %.12f, maximum distant cut success %.10f."%
      (float(gap),(1+sqrt(float(1-gap**2)))/2))
# Tight two-outcome examples with orthogonal arms in an accessible qubit.
for t in range(101):
    p = F(t,100)
    D = abs(2*p-1)
    assert 4*p*(1-p) + D**2 == 1
print("101 exact two-outcome equality checks passed.")

def shifts(L, d, m):
    # links oriented i -> i+1. Charge convention q_i = E_i - E_{i-1}.
    E, q = [m]*L, [0]*L
    for layer in (0,1):
        touched = set()
        for i in range(layer,L,2):
            j = (i+1)%L
            assert not (touched & {i,j})
            touched.update((i,j))
            E[i] += d
            q[i] += d
            q[j] -= d
        assert q == [E[i]-E[i-1] for i in range(L)] and sum(q)==0
    assert E == [m+d]*L and q == [0]*L

def cones(L):
    h = L//2
    # Every site can receive all bits in h rounds. The antipode is counted once.
    for i in range(L):
        ids = [i]+[(i-k)%L for k in range(1,h+1)]+[(i+k)%L for k in range(1,h)]
        assert sorted(ids) == list(range(L))
        assert (i+h)%L not in {(i+j)%L for j in range(1-h,h)}
    # CNOT copy of a computational label into blank neighbours.
    sites = {0}
    for step in range(1,h+1):
        pairs = [(step-1,step)]
        if step>1:
            pairs.append(((2-step)%L,(1-step)%L))
        assert len({x for e in pairs for x in e})==2*len(pairs)
        for src,dst in pairs:
            assert src in sites and dst not in sites
            sites.add(dst)
    assert sites==set(range(L))

tests=0
for L in range(4,15,2):
    cones(L)
    for m in (-2,0,3):
        for d in (-5,-1,1,2,6):
            shifts(L,d,m)
            shifts(L,-d,m+d)
    # Each string of X outcomes defines an unnormalized logical Kraus matrix.
    # Entries after removing the known common factor 2^(-(L+1)/2) are integers.
    for bits in product((0,1),repeat=L):
        parity = sum(bits)%2
        for b in (0,1):
            sign = (-1)**(b*sum(bits))
            for final in (0,1):
                initial = final ^ parity
                assert sign*(-1)**(b*initial) == (-1)**(b*final)
        tests += 1
print("Six even rings of lengths 4 to 14. Gauss, two layers of shifts,")
print("half-ring broadcast and all %d outcome matrices passed."%tests)

# Illustrative unit conversion, conditional on identifying K and the ruler.
rd = 147.09 * 10**6 * (648000/pi)*149597870700
lp = 1.616255e-35
K = (rd/lp)**2/(16*pi)
ell = (1e90/(12*K*sqrt(float(C))))**(1/3)
N = 17393 * 10**42
assert 1.42e-9 < ell < 1.43e-9
assert 3.47e116 < 12*K*sqrt(float(C)) < 3.49e116
print("Illustrative ruler %.7g m, K %.7g, P for one ruler %.7g."%
      (rd,K,12*K*sqrt(float(C))))
for d in (1,10**15,10**16,N//2):
    assert (N//2)%d==0
    side = d**(2/3)*ell
    print("d=%.7g, side=%.9g ruler units."%(d,side))
    if d>=10**16:
        assert side>2*22.8107
