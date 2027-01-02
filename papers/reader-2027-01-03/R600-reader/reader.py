"""Local R600 supplement. Exact arithmetic except for the final DFT cross-check."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
import math, cmath, re

root = Path(__file__).resolve().parents[1] / 'Draft-R600'
rows = (root / 'transverse.txt').read_text(encoding='utf8').splitlines()[2:8]
bounds = {}
for row in rows:
    a,b,c,d = map(int, re.findall(r'-?\d+',row[row.index('['):]))
    assert a < b < 0 < c < d
    bounds[row.split()[0]] = (Q(c,-a), Q(d,-b))
    assert (-b)*Q(1,2*10**12) > Q('9.2e-6')
    assert c*Q(1,2*10**12) > Q('.00215')
assert len(bounds)==6
# pi in (3.14159,3.14160), Taylor bounds on sinc(x) for x = pi/250.
l = Q('3.14159')/250
h = Q('3.14160')/250
wlo = Q(124,125)*(1-h*h/6)
whi = Q(124,125)*(1-l*l/6+h**4/120)
assert Q('.99197388') < wlo < whi < Q('.99197390')
a,b = bounds['-1/3']
x,y = a*wlo,b*whi
assert Q('228.07997') < x < y < Q('228.08006')
c,d = bounds['0']
s = Q(999,1001)
# Fits even the exact-alignment range at every allowed true zero-gas ratio.
assert a*s>y and d*s < x < y < c/s
assert all(n=='0' or y<f*s or x>g/s for n,(f,g) in bounds.items())
print('Noiseless uncorrected bias -1/3 yields (228.07997,228.08006).')
print('Only bias 0 accepts at 1000 ppm with exact orientation. Corrected ratio recovers -1/3.')
assert Q('6.50e-9')**2*2 < Q('9.2e-9')**2
assert wlo * Q('.00215') > Q('9.2e-6')
print('Uniform normalized absolute error of 6.50e-9 per retained sample suffices for readout alone.')
# The missing Fourier character is 250. Test equality of ratios to it modulo 500.
def same(j,k,n):
    return ((n-250)*(j-k))%500==0
legal=[]
for j,k in combinations(range(500),2):
    yes=all(same(j,k,n) for n in (0,2,-2))
    assert yes==(k-j==250)
    if yes:legal.append((j,k))
assert len(legal)==250 and set(sum(legal,()))==set(range(500))
print('124750 pairs checked. Precisely 250 disjoint missing pairs allow exact recovery.')
# All modes of the specified band. Real and imaginary coefficients are both active.
cfs={n:complex((n*31+7)%41-20,(n*17+2)%47-23)/41 for n in range(-249,250)}
roots=[cmath.exp(2j*math.pi*j/500) for j in range(500)]
y=[sum(cfs[n]*roots[(j*n)%500] for n in cfs) for j in range(500)]
assert abs(sum((-1)**j*z for j,z in enumerate(y))) < 1e-10
count=0
for a,b in legal:
    for n in (0,2,-2):
        wt=[(roots[(-j*n)%500]-(-1)**(j-a)*roots[(-a*n)%500])/500 for j in range(500)]
        assert abs(wt[a])+abs(wt[b]) < 1e-15
        assert sum(map(abs,wt)) <= math.sqrt(2)+1e-12
        est=sum(y[j]*wt[j] for j in range(500) if j!=a and j!=b)
        assert abs(est-cfs[n])<1e-12
        count+=1
print(count,'DFT reconstructions from 498 samples passed on a synthetic 499-mode input.')
