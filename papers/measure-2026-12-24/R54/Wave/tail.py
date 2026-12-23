"""Sharpen the existing radius-40 wave certificate with rational bounds."""
from fractions import Fraction as Q
from pathlib import Path
import re
from runpy import run_path

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
saved = (here / "results.txt").read_text(encoding="utf-8-sig").splitlines()
assert saved[-1] == "All interval checks passed."
assert saved[0] == "Signed lattice vectors excluding origin 267760"


def enclosure(prefix):
    row, = [x for x in saved if x.startswith(prefix)]
    center,radius = re.findall(r"\[([^ ]+) \+/- ([^\]]+)\]",row)[-1]
    c,r = Q(center),Q(radius)
    assert r>0
    return c-r,c+r


_,moment = enclosure("Uncounted fourth moment")
dlo,dhi = enclosure("Finite sums")
assert 0<moment<15693968 and dlo<dhi<0

# Recheck the rational ingredients of the sender bound (no time simulation).
point = run_path(str(here.parent / "Point" / "check.py"))
point["endpoint_check"]()
point["coefficient_check"]()
K = 1256                         # 400 pi > 400 x 3.14
assert 2900000+Q(7500000000,K) < 8900000
c = Q("1.18")
v = Q("2.30")
assert 8*v**4 > c**6*(v+2)**3

# v(2)<4.16 from Point. At v=6.4 already v+2 log v>10.
v = Q("6.4")
t = (v-1)/(v+1)
assert v+4*sum(t**j/j for j in range(1,16,2))>10
a = Q(16,7)
assert 3*v/(v+2)==a and Q(18*4,6**3)==Q(1,3)
assert 16*Q(6,7)**6 < 7          # 4*max |f| < 1
norm2 = 4+4*Q(64,49)


def H(j):
    return (Q("6.16")**j+Q("8.4")**j)/2


majorant = ((2*a*a*H(1)+H(2)/3)/8+4*a*H(2)+H(3)*norm2)/24
assert majorant<180
tail = 4*moment*180*8900000/(c*K**7)
assert tail<Q("0.000017285")
lo,hi = -dhi-tail,-dlo+tail
assert Q("614.5675159")<lo<hi<Q("614.5675521")
print("Rechecked Point sender estimates and read Wave/results.txt.")
print("Receiver k^2 |I2| majorant < 180")
print("Absolute radius-40 remainder for D < 0.000017285")
print("614.5675159 < |D| < 614.5675521")
for target,limit in (("614.5675","1.34e-7"),("614.567534","4.61e-8")):
    d = Q(target)
    assert Q(11,7)*max(abs(lo-d),abs(hi-d))/d < Q(limit)
    print(f"Target {target}: absolute phase mistuning < {limit} rad")
assert lo>Q("614.5675")
