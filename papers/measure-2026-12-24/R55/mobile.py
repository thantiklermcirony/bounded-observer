"""Fully mobile version. Bounds in Mobile.md. Standard library only."""
from fractions import Fraction as F
from math import comb,factorial
if not __debug__: raise RuntimeError("Keep assertions enabled")
pi=F(22,7)
E=10**18
M=10**13
A=10**60
root=10**30
r=F(E,root)
N=4913
assert A==root**2 and E==10**5*M and 2*(14736+2*(14736)+3)*M<E
# Frozen branch time. tau=log((v+2)/3)/3. At z=1, v>2.3.
def lowerexp(x):return sum(x**k/factorial(k) for k in range(11))
assert lowerexp(3*F('.55'))>5
assert lowerexp(3*F('.42'))>F(15,1)/F('4.3')
assert lowerexp(F('.85'))>F('2.3')
assert F(3,1)/F('4.3')<F('.7')
# High-derivative radial moments.
def gradlap(weighted):
    a=[(-1)**j*comb(6,j) for j in range(7)]
    def lap(v):return [v[i]*(2*i)*(2*i+1) for i in range(1,len(v))]
    if weighted:a=lap(a)
    c=[2*i*x for i,x in enumerate(lap(a))]
    u=sum(F(x*y,2*i+2*j+1) for i,x in enumerate(c) for j,y in enumerate(c))
    return u*50**6*F(1000,12*F(1024,45045)**2)
s3,t3=gradlap(False),gradlap(True)
assert s3<F('8.18e17') and t3<F('3.23e21')
assert 3*(2*pi*5)**2<55**2
low=sum((24*j*j+2)*55*j for j in range(1,6))
assert low==298650 and (2450000-low)**2>F(26,5*31**4)*s3
assert 427000000**2>F(52,31**4)*t3
coh=F(59,4000)*(F('23.5')*2450000+F(427000000,200000))/8
assert coh<106158
gain=5*142*F('.55')+2*F('2.2')*F('.42')*coh
print('High radial bounds',float(s3),float(t3))
print('Weighted displacement and load factor',float(coh),float(gain))
assert gain<197000
# Mask plateau: the packet strip is 8x wider.
eps=F('8e-17')/8**64
assert 3*F(8,40000)**2<F('0.00035')**2
assert eps<F('1.3e-74')
# Derivative envelopes up to order 4, x/r coordinates.
assert 1+126+420+540+315+70==1472
assert 3503*4**6<15000000 and F(630,256)<400
assert all(1472*9**j<=400**j for j in range(2,5))
def U(d):return 15000000*3212**d
assert 3*(3*50*U(3))**2<(2*10**20)**2
assert 9*50**2*U(4)<5*10**25
P,G,L=14000000,2*10**20,5*10**25
# Signal direct term, field-linear term and quadratic terms.
sumq=F('23.5')+F(1,200000)
sumq2=F('23.5')**2+F(1,200000)**2
direct=root*sumq*N*P*eps/16
linear=2*(1+2*7000)*sumq*N*L*F(59,4000)*eps/8
contact=2*eps*N**2*sumq2*(P**2+5*G**2)/16
assert direct+linear+contact<F('1e-20')
print('Large mask norm tail',float(eps))
print('Signal errors',float(direct),float(linear),float(contact))

# All orbital partners share the band, including those near rest.
# A moving and a resting mask at a handover contribute two small tails.
# Central controls have wide masks and the same or smaller allowances.
gate_mask=pi*(2*29472*F('8e-17')+2*15000*eps)
assert gate_mask<F('2e-11')
mixed=2*r*(F('23.5')*3503+F(14000000,200000))/32
# Reuse rounded upper bounds on other terms from budget.py.
other=F('1e-15')+F('1e-25')+F('2e-12')+F('1e-25')
error=r*gain+mixed+other+gate_mask+direct+linear+contact
assert error<F('2.03e-7')
assert F('0.000475')<F('0.021795')**2
assert 1-(F('.021795')+error)**2>F('.9995249')
print('Mixed cost',float(mixed),'total norm bound',float(error))
print('Stored success above 0.9995249 using nominal success >0.999525.')
# Reference gate pressure even with all pulses at the same site and time.
amp=pi*45000*121*10**6/A
U0=amp*140*10**5
U1=amp*840*10**10
U2=amp*4200*10**15
r0=9*U0
r1=12*U0+9*U1
r2=32*U0+24*U1+9*(U2+F(2,3)*U1)
p0,p1=r0+13*r1,2*r1+13*r2
assert r0+p0<F(1,13) and p0<F(2,13**2)
assert r1+p1<F(2,13**2) and p1<F(4,13**3)
print('Gate volume-work bounds',float(r0),float(p0),float(r1),float(p1))
