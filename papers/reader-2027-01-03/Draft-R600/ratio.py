"""R600. Convert the outward coefficient intervals to gain-independent decisions."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import re
import cmath
here=Path(__file__).resolve().parent
source=here/'transverse.txt'
if not source.exists():source=here.parent/'R600-transverse/transverse.txt'
data=source.read_text(encoding='utf8').splitlines()[2:8]
assert [s.split()[0] for s in data]==['-1','-1/2','-1/3','0','1/2','1']
bounds=[]
scale=10**6
emp=Q(1,1000)
low=(1-emp)/(1+emp)
high=1/low
tilt=Q(1,2500)
drift=(1-tilt)/(1-3*tilt)
def digits(a,b):
    return (int(a*scale),int(b*scale)+1)
print('label, ideal ratio, guaranteed range with tilt and error (all times 10^6)')
for line in data:
    a,b,c,d=map(int,re.findall(r'-?\d+',line[line.index('['):]))
    assert a<b<0<c<d
    u,v=Q(c,-a),Q(d,-b)
    assert v-u<Q(1,10000)
    bounds.append((u,v))
    print(line.split()[0],*digits(u,v),*digits(u*low,v*high*drift))
gaps=[]
print('adjacent pair, threshold times 10^6, remaining gap floor times 10^6')
for i,((a,b),(c,d)) in enumerate(zip(bounds,bounds[1:])):
    x=a*low;y=d*high*drift
    cut=Q(int((x+y)/2*scale),scale)
    assert y<cut<x
    gaps.append((a-d)/(a+d))
    print(i,int(cut*scale),int((x-y)*scale))
assert gaps.index(min(gaps))==1
assert Q('.0024304')<min(gaps)<Q('.0024305')
print('Worst protected ratio error (enclosure convention) in ppm',*digits(min(gaps),min(gaps)))
a,d=bounds[1][0],bounds[2][1]
assert a*(1-Q('.001215'))**2>d*(1+Q('.001215'))**2
assert bounds[1][1]*(1-Q('.001216'))**2<bounds[2][0]*(1+Q('.001216'))**2
print('True independent per-amplitude tolerance in (1215,1216) ppm with exact alignment')
cases=0
for (a,b),theta,phi,origin,amp in product(bounds,[0,.0004],[0,.7,1.1],[0,.3,1.7],[.01,9,2000]):
    u=1-theta
    coef=(float(a+b)/2)
    z=amp*cmath.exp(.74j+1j*origin*.012)
    p=z*(-1)*(1-1.5*u)
    side=[z*coef*u/2*cmath.exp(1j*sign*(4*origin-2*phi)) for sign in (-1,1)]
    cross=side[0]*side[1]/p**2
    expected=(coef*u/(3*u-2))**2
    assert abs(cross/expected-1)<3e-14
    assert abs(abs(side[0]/side[1])-1)<1e-14
    cases+=1
print(cases,'gain, orientation and origin invariant examples')
