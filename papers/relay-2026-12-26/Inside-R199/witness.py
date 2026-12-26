"""Directional moments and the two Pauli-Fierz exclusions in Witness.md."""
from fractions import Fraction as F
import math
import numpy as np

# Each rational interval encloses atanh(b)/b. The tail is positive.
def H(b, n=40):
    lo = sum(b**(2*i)/(2*i+1) for i in range(n))
    return lo, lo + b**(2*n)/((2*n+1)*(1-b*b))

# M=K=1. Bound the classical support and a coherent upper trial.
def bounds(p,b,d):
    l,h = H(b)
    L = lambda a: (b*b + 1-(1-b*b)*a)/2
    P = lambda a: b+((1+b*b)*a-1)/(2*b)
    miss = max(abs(p-P(l)),abs(p-P(h)))
    return p*b-L(l)-d, p*b-L(h)+miss**2/2+d*h

def reject(ps,es,err):
    a,b,c=es[0]+err,es[1]-err,es[2]+err
    i,j,k=[p*p for p in ps]
    assert a*j>b*i and c*j<b*k and b>0
    # q >= (b*b+2*b*m)/j. Intersect both upper half planes.
    lo=(i*b*b-j*a*a)/(2*(a*j-b*i))
    hi=(k*b*b-j*c*c)/(2*(c*j-b*k))
    assert lo>hi
    print(f'  Uniform excitation error {float(err):g} requires m >= {float(lo):.7f} and m <= {float(hi):.7f}.')

d=F(1,20000)
p=list(map(F,('0.51','1.075','1.58')))
v=list(map(F,('0.3','0.6','0.8')))
e=list(map(F,('0.07750','0.33462','0.69127')))
print('Moderate momenta. M=K=1 and J=0.0001.')
for b,low in zip(v,["1.031732","1.155245","1.373265"]):
    l,h=H(b)
    assert F(low)<=l<=h<=F(low)+F('0.000001')
print("All three moment premises of Witness.test passed.")
for i in range(3):
    l,h=bounds(p[i],v[i],d)
    print(f'  P={float(p[i]):.3f}  excitation bracket [{float(l):.10f}, {float(h):.10f}]')
    if i==1:assert l>e[i]
    else:assert h<e[i]
reject(p,e,F('0.0002'))
print('Wide momenta. M=K=1 and J=0.01.')
d=F(1,200)
z=F(3,5)
u=(1-2*z/3)**2/2+z*z/3+d*(1+z*z/3)
assert u==F('0.3056')
reject([1,4,24],[u,3-d,24+d],F('0.02'))

# Independent quadrature of energy, mean momentum and coherent variance.
u,w=np.polynomial.legendre.leggauss(220)
for b in np.linspace(.01,.99,99):
    h=math.atanh(b)/b
    den=1-b*u
    tr=1-u*u
    S=np.dot(w,tr*b*b/den)/4
    C=np.dot(w,tr*b*b/den**2)/4
    displacement=np.dot(w,tr*(u*b*b/den**2+2*b/den))/4
    variance=np.dot(w,2+tr*b*b/den**2)/4
    assert abs(2*S-(1-(1-b*b)*h))<1.e-12
    assert abs(C-(h-1))<1.e-12 and abs(variance-h)<1.e-12
    assert abs(displacement-((1+b*b)*h-1)/(2*b))<1.e-12
    assert abs(b*displacement-S-C)<1.e-12
    # Sharp classical compensation criterion in the marginal case m=2K/3.
    assert 2/(3*(1-b*b)**1.5) > (1/(1-b*b)-h)/(b*b)
print('99 angular quadratures matched the support, momentum, energy and variance.')
print('Bounds use exact rational arithmetic. Decimal output is rounded.')
