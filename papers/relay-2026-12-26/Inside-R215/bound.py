"""Exact continuum margins for the two compact preparations. Divide by 4*pi."""
from fractions import Fraction as F
from math import ceil,sqrt

def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
def integral(p):
    return sum(F(x,i+1) for i,x in enumerate(p))

f=[1,0,0,-10,15,-6]
df=[i*a for i,a in enumerate(f) if i]
R=40
Q0=R**3*(F(1,3)+integral(mul([1,2,1],mul(f,f))))
K=F(5,2)*R*integral(mul([1,2,1],mul(df,df)))
gam=F(1,4)
a=F(1,2)-gam/4
print('Q0/(4 pi)',Q0,'  gradient/(4 pi)',K)
def floor8(x):return (x*10**8//1)/10**8
for imbalance in (F(0),F(1,20)):
    gap=gam*R**3/9-K-imbalance**2*Q0
    assert gap>0
    E=2*Q0-gap
    # sufficient radius^2 >= 4 gamma sqrt(2/a) E_bar^2 / (a gap_bar).
    C=4*gam*E**2/(a*gap)
    r=ceil(sqrt(float(C)*sqrt(float(2/a))))
    assert r**4>=C*C*2/a>(r-1)**4
    print('imbalance',imbalance,'gap/(4 pi) >=',gap,'  gap/Q0 >= %.8f'%floor8(gap/Q0))
    print('sufficient continuum radius',r,'both sign margins/Q0 >= %.8f'%floor8(gap/(4*gam*Q0)))
    print('conservative absolute readout tolerance/Q0 < %.8f'%floor8(gap/(2*Q0)))
# Check the u-only inversion and contraction on sampled complex values.
import cmath
largest=0
for i in range(12):
    for j in range(12):
        for sign in [-1,1]:
            u=2**(i-6)*cmath.exp(.1j*i)
            v=2**(j-6)*cmath.exp(sign*.35j*j)
            def correction(w):
                y=abs(w)**2
                return float(2*gam)*u*y*(1+y)/(1+abs(u)**2+y)**2
            b=v+correction(v)
            w=0j
            for _ in range(24):
                w=b-correction(w)
            largest=max(largest,abs(w-v))
assert largest<1e-12
print('288 complex reconstruction checks passed at 1e-12.')
