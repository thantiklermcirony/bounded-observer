"""R112 receiver. Standard Python 3, no dependencies.
Proof constants use rational bounds. Final two tests are small diagnostic
controls of conjugation and stress, not simulations of the full register.
"""
from fractions import Fraction as Q
from math import comb, sin, cos, pi
from cmath import exp

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled")

# Elementary Machin identity and alternating arctangent bounds.
def atan(m):
    a=sum(Q((-1)**k,(2*k+1)*m**(2*k+1)) for k in range(10))
    return a,a+Q(1,21*m**21)

x,y=atan(5)
v,w=atan(239)
pilo,pihi=Q("3.14"),Q(22,7)
assert pilo < 16*x-4*w < 16*y-4*v < pihi
target=Q(".56")
width=Q(".002")
mollifier=Q(".0005")
jitter=Q(".0005")
last=Q(".60")
window=2*width+mollifier+jitter
assert target-window==Q(".555") and target+window==Q(".565")
assert last<1 and last<1+target-window
assert 2*comb(8,4)*Q(64,35)==2**8
peak=Q(64,35)/width
operator=pihi*peak/2
assert operator<1437 and 2*pihi+operator<1500
offset=Q(".0004")
centre=Q(".0103")
scale=Q(".0016")
low=(Q(".0080")-offset-centre)/scale,(Q(".0094")+offset-centre)/scale
high=(Q(".0112")-offset-centre)/scale,(Q(".0126")+offset-centre)/scale
assert low==(Q(-27,16),Q(-5,16))
assert high==(Q(5,16),Q(27,16))
assert 2*scale==Q(".0032")
print("time support [0.555, 0.565], including initial offset <= 0.0005")
print("signed normalized field after offset: magnitudes from 5/16 through 27/16")

# Derivatives of conditional phases, wavefunctions and clock projection.
assert pihi*peak*width<6
C=[1]
for j in range(8):
    C.append(6*sum(comb(j,k)*C[k] for k in range(j+1)))
D=sum(comb(8,k)*C[k] for k in range(9))
assert D==64684927
K=100000
tail=D*(Q(2,1)/(width*(K+1)))**8
norm=(2+last*operator)*tail
assert norm<Q("0.0000056")
bare_norm=2*pihi*K+operator
mass=1_300_000
assert mass-2*bare_norm>39000

# Diagnostic probability bounds use upward-rounded decimal strings.
def upper(v,digits):
    q=10**digits
    z=-((-v.numerator*q)//v.denominator)
    return "%d.%0*d" % (z//q,digits,z%q)

print("normalized derivative coefficient",D)
print("one-clock projection tail <=",upper(tail,13))
print("one-branch norm error <=",upper(norm,12))
print("positive mass margin > 39000 per pair")

x=5*pilo/32
sine_lo=x-x**3/6
assert 0<x<1
single=(1-sine_lo)/2+norm
cap=Q(".265")
assert single<cap
def binomial(n,p):
    return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(n//2+1,n+1))
N=145
error=binomial(N,cap)
assert error<Q("8.4e-10")
assert norm**2<Q("3.2e-11")
print("single linear read error <=",upper(single,10))
print(N,"linear reads, majority error <=",upper(error,15))
print("one comparator read error <=",upper(norm**2,15))

# Dust accounting in the stated coordinate normalization.
mu=Q(1,1000)
volume=Q(".006")*10**16
for which,m in (("quantum linear",N*mass),("quantum comparator",mass),
                ("classical clock, linear",1500*N)):
    density=mu/m
    count=volume*density
    assert count>300
    print(which,"mass",m,"coordinate volume per element",m/mu,
          "mean elements in example strip >=",count.numerator//count.denominator)
assert density>0

# Independent toy check of the opposite complex conjugate (a negative
# transpose in a fixed basis), using two clock modes and a readout spin.
def act(a,v):
    return [sum(x*y for x,y in zip(row,v)) for row in a]
def mean(v,a):
    return sum(x.conjugate()*y for x,y in zip(v,act(a,v)))
def dual(a):
    return [[-x.conjugate() for x in row] for row in a]
def evolve(h,v,t):
    # A short Taylor step applied to each side independently.
    out=v[:]
    term=v[:]
    for k in range(1,23):
        term=[-1j*t*x/k for x in act(h,term)]
        out=[x+y for x,y in zip(out,term)]
    return out

G=[[1,0,1j,0],[0,-1,0,-1j],[-1j,0,1,0],[0,1j,0,-1]]
D0=[-1,-1,1,1]
p=[2**(-0.5),2**(-0.5),0.,0.]
q=[x.conjugate() for x in p]
excursion=0.
for j in range(100):
    rate=(cos(.1*j)+sin(.25*j))*.55
    H=[[rate*G[i][k]+(D0[i] if i==k else 0) for k in range(4)] for i in range(4)]
    p=evolve(H,p,.03)
    q=evolve(dual(H),q,.03)
    assert max(abs(x.conjugate()-y) for x,y in zip(p,q))<1e-12
    assert abs(mean(p,H)+mean(q,dual(H)))<1e-12
    assert abs(mean(p,G)+mean(q,dual(G)))<1e-12
    excursion=max(excursion,abs(mean(p,G)))
assert excursion>.01
print("small noncommuting clock: individual force varies, paired force cancels")
# Endpoints independently checked for the sign with a complete gate.
for a,b in (low,high):
    for i in range(101):
        u=float(a+(b-a)*i/100)
        state=[exp(-1j*pi*u/4)/2**0.5,exp(1j*pi*u/4)/2**0.5]
        sy=mean(state,[[0,-1j],[1j,0]]).real
        assert sy*(1 if u>0 else -1)>float(sine_lo)
print("202 equatorial probability controls passed")
print("PASS")
