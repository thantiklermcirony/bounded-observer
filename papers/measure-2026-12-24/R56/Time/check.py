"""Clock reflection and work bounds for the regulated R55 recorder.
All assert statements use rational arithmetic. No imports outside Python 3.
"""
from fractions import Fraction as F
from math import comb, factorial

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
pi=F(22,7)

def times(a,b,n=3):
    # Absolute derivative bounds for a pointwise product.
    return [sum(comb(i,j)*a[j]*b[i-j] for j in range(i+1)) for i in range(n+1)]

def comp(f,d):
    a,b,c=d
    return [f[0],f[1]*a,f[2]*a*a+f[1]*b,
            f[3]*a**3+3*f[2]*a*b+f[1]*c]

def bound(v,u):
    assert all(a<=b for a,b in zip(v,u)),(v,u)

def lap(c):
    return [c[j]*2*j*(2*j+1) for j in range(1,len(c))]

def moments(c,h):
    # torus-mean squared Sobolev norms on the signed and original balls
    v=[]
    for j in range(h+1):
        if j and j%2==0:
            c=lap(c)
        f=[2*i*x for i,x in enumerate(c)] if j%2 else c
        den=1 if j%2 else 3
        s=sum(F(x*y,2*i+2*k+den) for i,x in enumerate(f) for k,y in enumerate(f))
        v.append(s*10**3*50**(2*j)/(12*F(1024,45045)**2))
    return v

# Clock coordinate x is background proper time in H0 units.
w=F(1,10**6)
T=F('0.55')
assert sum(F(165,100)**j/factorial(j) for j in range(9)) > 5
assert F('0.332732')+w < F(1,3)
assert F('0.0000434')+F('0.000005')+w < F('0.00005')
# z'=v+4+4/v, min 8. Derivative bounds from 1<=v<=13.
b=[F(7,3),3,9,135]
v2=[15,45,135,405]
z1=[18,81,675,20000]
f=comp([1,14,96,8000],z1[:3])
pref=times([F(x,12) for x in b],f)
bound(pref,[F(1,5),100,20000,2*10**7])
assert 1+F(9,31)<2 and 1+F(18+9,31)+F(54,31**2)<4

# Q combines spin gates, scalar contact and B-pulse coherent expectation.
pulse=comp([3,840,4200,10**6],[x*10**5 for x in z1[:3]])
gate=[pi*45000*10**5*x for x in times(z1,pulse)]
s=[(-1)**j*comb(6,j) for j in range(7)]
contact=[]
for j,(c,strength,roots) in enumerate([
        (s,F(47,2),[156000,5*10**7,18*10**9,7*10**12]),
        (lap(s),F(1,200000),[71*10**5,28*10**8,14*10**11])]):
    m=moments(c,len(roots)+1)
    for i,r in enumerate(roots):
        assert m[i+1]*m[i+2]<r**4
    force=[strength*x for x in times(pref,[r*t for r,t in zip(roots,[1,1,2,4])],len(roots)-1)]
    bound(force,([8*10**5,7*10**8,5*10**11,6*10**14] if j==0 else [8,7000,7*10**6]))
    print('A' if j else 'B','force derivatives',*[float(x) for x in force])
    contact.append([strength**2*x/576 for x in times(times(f,f),
         [2*u*m[1]+36*v*m[0] for u,v in zip(times(b,v2),z1)])])
V=[8*10**5,7*10**8,5*10**11,6*10**14]
ell=[2*x for x in times(V,[7000]+V[:3])]
for i in range(4):
    assert gate[i]+max(c[i] for c in contact)+ell[i] < 10**14*10**(8*i)
print("Gate/phase derivative envelope passed through order three.")
# Kinetic derivatives in proper time, per mass.
# dE/dx=-h p^2/(b^2 E). With y=p^2/(b^2 E^2), y'=-2h y(1-y).
# log(E)'=-h y and 0<=y<=1. Bounds h<=3, |h'|<=18, |h''|<=270.
bound([3,18+3*6,270+2*18*6+3*(2*18+6*6)],[3,36,702])
assert (3**3+3*3*36+702)*10**18<10**22

# On the displaced vacuum and the first three excitation sectors.
Vrot=times([1]*4,V,2)
L0=54*10**6
L1=3*10**13
L2=3*10**16
# B pulse has its linear expectation removed. A pulse force <=8.
bound([7000**2+3+4*(7000+Vrot[0])+2*8*7000]+
      [14004*Vrot[j]+ell[j] for j in (1,2)],[L0,L1,L2])
bound([1,L0,L0**2+L1,L0**3+3*L0*L1+L2],[(55*10**6)**j for j in range(4)])
assert 4*pi/w<13*10**6
g=68*10**6
assert F(35,128)>F(1,4) # mean sin^8
P=10**18
D1,D2,D3=2*10**22,2*10**30,2*10**38
m1=F(D1,P)
m2=2*m1**2+F(D2,P)
m3=6*m1**3+6*m1*F(D2,P)+F(D3,P)
bulk=g**3+6*m1*g**2+(7*m1**2+4*m2)*g+m1**3+4*m1*m2+m3
jump=2*D1+6*m1*g+2*(m1**2+m2)
# Integral sqrt int k^2/(P+k)^6 dk, times 2/sqrt(2*pi) < 1/(5 P^1.5)
assert F(4,6*30)<F(1,25)
clock=F(1,1000)*((T+w)*bulk+4*jump)/(5*10**27)
assert clock<F('6.68e-8')
print('Bulk and endpoint constants',float(bulk),float(jump))
print('Clock norm error below',float(clock))

# R55 envelopes with the launch delay. Uniform bound over each enlarged gate.
assert F(18*22,10)*(F(1,8)+F(1,10))<10
load=5*142*14001*F(1,10**12)
cross=F(1,4*10**12)*(3503*F(47,2)+70)
# Self terms use the R55 pointwise load bound. The remaining gate terms
# use conservative rational roundups from Base/budget.py.
delta=(T+w)*(load+cross+F('1e-16'))+10*(F('2e-11')+F('1.4e-12')+
    F('1e-29'))+100*F('2e-29')+clock
assert delta<F('5.55e-6')
assert 1-(F('.0218')+delta)**2>F('.999524')
print("All norm errors at first exit below",float(delta))

# Work in the moving slots at the endpoint.
# z(2.3) < 5.5 via log(2.3) < 0.85.
assert sum(F(17,20)**j/factorial(j) for j in range(4))>F(23,10)
assert (F('2.3')**3-1)/3+F('1.7')<F('5.5')
assert 1+F('1.24999')**2 > F('1.60')**2
assert 1+(F('1.25001')/F('2.3'))**2<F('1.14')**2
work=14736*10**13*F('.46')
assert work>67*10**15
tail=F(g,work-6*10**16)
assert tail<F('1e-8')
assert 7000**2+5*7000+4 < 5*10**7
late=2*10**16*(F((13*10**6)**4,P**3)+(5*10**7)**5*(F(1,P**4)+F(13*10**6,P**5)))
assert late<F('6e-10')
assert delta+late<F('5.55e-6')
print("Extra exit error through another 10^16 time units below",float(late))
success=1-(F('.0218')+tail+delta+late)**2
assert success>F('.999524')
assert 1-(F('.0218')+F('1e-8')+F('5.55e-6'))**2 > F('.999524')
print("Free carrier energy released above",float(work))
print("Reference final low-momentum norm below",float(tail))
print("Joint correct record and high positive momentum probability above",float(success))
# Keeping the unmodified direct term as a scalar potential on the |P| clock.
bare=F(47,4)*10**30
Cmin=bare*8*F(1,2)*F(3,4)**3
variation=bare*(81+18**2*14)*w
overlap=(2*variation+10**19)/(2*Cmin)
assert overlap<F('.003')
print("Bare additive clock, midpulse overlap with signed trial below",float(overlap))
print("Conditional on the R55 reference and error inputs, all checks passed.")
