"""Exact bounds on geometry, stress, gates and record, and finite circuit replay.
Use standard Python 3 with assertions enabled.
"""
from fractions import Fraction as F
from math import comb
from itertools import product

if not __debug__:
    raise RuntimeError('Enable assertions')
p=F(22,7)
m=8
N=(2*m+1)**3
L=F(1,5)
r=F(1,50)
ell=r/m
A=10**44
rootA=10**22
assert rootA**2==A

def log_pair(v):
    x=(v-1)/(v+1)
    assert 0<=x<1
    low=2*sum(x**(2*i+1) / (2*i+1) for i in range(100))
    return low,low+2*x**201/(201*(1-x**2))

def z(v,i=0):
    return (v-1+2*log_pair(v)[i])/3

assert z(F(7,3))>1 and z(F(12))>5 and z(F(13))>F(11,2)
for end,window,rate in [(F(7,3),F(3,4),F(9,100)),(F(12),F(2),F(267,10000))]:
    assert end**2 > (rate*(end+2)**2)**3
    assert F(9,4)*3*r*r < (F(49,50)*window*rate)**2
    print('minimum path budget',float(window*rate),'smooth peak speed below 0.98')

def shape(u):
    t=abs(u)
    return 1-10*t**3+15*t**4-6*t**5 if t<=1 else F(0)

for i in range(-32*m,32*m+1):
    assert sum(shape(F(i,32)-j) for j in range(-m,m+1))==1
sites=list(product(range(-m,m+1),repeat=3))
assert len(sites)==N and len(set(sites))==N
print('stations',N,'station radius below',float(ell*F(7,4)))

# Replay the two supported branches of fanout, field-controlled sign, and decoding.
center=sites.index((0,0,0))
def fanout(bits):
    c=bits[center]
    return tuple(b^(c if i!=center else 0) for i,b in enumerate(bits))
for val in (0,1):
    launch=tuple(val if i==center else 0 for i in range(N))
    encoded=fanout(launch)
    assert all(b==val for b in encoded)
    assert fanout(encoded)==launch
print('All physical signs match on both branches. Inverse clears the extra shares.')

# Normalization and spatial derivative bounds on the unit control ball.
integral=sum(F((-1)**j*comb(6,j),2*j+3) for j in range(7))
assert integral==F(1024,45045)
i0=sum(F((-1)**j*comb(12,j),2*j+3) for j in range(13))
c=[(-1)**j*comb(6,j)*2*j for j in range(7)]
i1=sum(F(c[j]*c[k],2*j+2*k+1) for j in range(1,7) for k in range(1,7))
i2=sum(F(c[j]*c[k]*(2*j+1)*(2*k+1),2*j+2*k-1)
       for j in range(1,7) for k in range(1,7))
norm=(L/ell)**3/(12*integral**2)
v0,v1,v2=norm*i0,norm*i1/ell**2,norm*i2/ell**4
D=80000000
assert v1*v2<D**4
assert v0<800000 and v1<3*10**12
print('Bounds on control <S^2>, <grad^2>, <Lap^2>',*(float(x) for x in (v0,v1,v2)))

# W, free amplitude, control angle.
W=F(59,4000)
assert W**3 > F(4**4,(12*36)**3)
assert (F(7,3))**4 < 2**6
assert F(23,10)**4*8 > F(43,10)**3 and z(F(23,10),1)<1
assert 140*F(1,4)**3*8 < 18
assert F(13,6)**2<5
B=4*p*W*D/rootA
theta=B*B/2+18*p*p*(v0+5*v1)/(4*A)
assert 2*1051**2>9394*F(46,3)**2
assert 2>F(34301,6000**2)
gamma=1100
err=8*(N*B*(1+2*gamma)+theta*N*N)
print('B, theta, all 4 gate errors together',*(float(x) for x in (B,theta,err)))
assert err<F(2,10**7)
assert F(99952,100000)-err>F(999519,1000000)

# Assigned density perturbations R=h^2 u, pressure p=-R-v R_v at fixed branch.
# z_v<=1, |z_vv|<=2/3. z widths 1/8 or larger.
def stress(label,U,U1,U2):
    r0=9*U
    r1=12*U+9*U1
    r2=32*U+24*U1+9*(U2+F(2,3)*U1)
    p0=r0+13*r1
    p1=2*r1+13*r2
    print(label,*(float(x) for x in (r0,r1,p0,p1)))
    assert r0+p0<F(1,13) and p0<F(2,13**2)
    assert r1+p1<F(2,13**2) and p1<F(4,13**3)

unit=p*N*(L/ell)**3/(12*integral*A)
stress('control max rho,rho1,p,p1',unit*140*8, unit*840*8**2, unit*4200*8**3)
unit=F(46,3)*(L/r)**3/(24*integral*rootA)
stress('signal max rho,rho1,p,p1',unit,unit*14,unit*96)
print('All geometry, register and error checks passed.')
