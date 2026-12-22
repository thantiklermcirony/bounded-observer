"""Exact certificates for sampling offsets and a high-precision, nonquadratic Weyl probe."""
from decimal import Decimal as D,getcontext
from fractions import Fraction as Q
from math import prod,factorial
getcontext().prec=120
# Radius two on configurations and one on momenta. Minimum channel separation is eight.
radii=list(range(4,77,8))
cube={i:Q(1,prod(i*i-j*j for j in radii if j!=i)) for i in radii}
for k in range(10):
    assert sum(x*j**(2*k) for j,x in cube.items())==int(k==9)
weights={}
for j,x in cube.items():
    w=(D(abs(x.numerator))/D(x.denominator))**(D(1)/3)*(1 if x>0 else -1)
    weights[j]=w
unit=10**20
floors={j:int(w*unit)-(w<0) for j,w in weights.items()}
for j,x in cube.items():
    f=floors[j]
    assert f**3<=x*unit**3<=(f+1)**3
assert not (sum(floors.values())<=0<=sum(floors.values())+len(weights))
z=sum(weights.values())
print("one copy normalization %.10g, certified nonzero"%z)
offsets={j*sgn:t/(2*z) for j,t in weights.items() for sgn in (-1,1)}
for k in range(18):
    assert abs(sum(t**3*m**k for m,t in offsets.items()))<D("1e-73")
links={s+d for s in offsets for d in range(-3,4)}
assert len(links)==7*len(offsets) and 0 not in links
print("distinct offsets",len(offsets),"disjoint displacement slots",len(links),"reach",max(links))
print("sum |weights| %.4f"%sum(map(abs,offsets.values())))
# One-sided shifts at a uniform time, exact second-order interpolation.
u={4:Q(2),8:Q(-1)}
assert sum(u.values())==1 and sum(m*v for m,v in u.items())==0
pos={s+d for s in u for d in range(-3,4)}
assert pos.isdisjoint({-e for e in pos})
print("quadratic test, opposite contractions available:",not pos.isdisjoint({-e for e in pos}))
# Reduced tilted Hamiltonian derivatives at fixed independent local jets.
# C=-6, v=1, T1=3/4, L=5/4, D1=0. Delta=(L+tau D)^2-tau^2*(2C+D^2)
# H=(L+tau D-sqrt(Delta))/tau^2, so sqrt is of an affine function of C,D.
t=Q(3,4)
b=Q(5,4)
delta=b*b+12*t*t
for r in (3,5):
    # product of pure rth derivatives in C,D at this point
    falling=Q(1)
    for k in range(r): falling*=Q(1,2)-k
    jet=falling**2*(-2*t*t)**r*(2*b*t)**r*delta**(1-2*r)/t**4
    assert jet<0
    print("tilted density product H_C^%d H_D^%d = %.9g"%(r,r,float(jet)))
def cosm1(x):
    t=D(1)
    v=D(0)
    for k in range(1,50):
        t*=-x*x/((2*k-1)*(2*k))
        v+=t
    return -v
print("quartic/cubic probe, hbar^2 coefficient per volume")
print(" a        pair +/-4           signed filter          filter / a^12")
for k in (8,9,10,11,12):
    a=D(1)/2**k
    def probe(c):
        return sum(v**3*cosm1(m*a) for m,v in c.items())/(4*a**6)
    out=probe(offsets)
    print("2^-%d     % .6e       % .6e       % .6e"%(k,probe({-4:D('.5'),4:D('.5')}),out,out/a**12))
expected=1/(16*z**3*factorial(18))
assert abs(out/a**12/expected-1)<D('.001')
# Constructive masks at arbitrary orders. Work on their factors, avoiding huge arrays.
for M in (1,2,4,8):
    ks=[(r,6*r-1) for r in range(3,2*M+2,2)]
    power=sum(k for r,k in ks)
    assert all(3-6*r+k==2 for r,k in ks)
    print("through hbar^%d: %d factors, %d decimal digits in largest ternary-mask index"%
          (2*M,power,len(str(3**power))))

# Four free references. Check both original constraints on tilted off-diagonal metrics.
from random import Random
from math import sqrt
rng=Random(1303)
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def vec():return [rng.uniform(-.75,.75) for _ in range(3)]
for test in range(120):
    # Cholesky factor of inverse metric, h^{-1}=L L^T
    L=[[rng.uniform(.6,1.4) if i==j else rng.uniform(-.2,.2) if i>j else 0
        for j in range(3)] for i in range(3)]
    v=1/prod(L[i][i] for i in range(3))
    tau=vec() if test%2 else [0.,0.,0.]
    Dg=vec()
    Cg=-20*v-3/v
    metricTauSq=sum(dot(x,tau)**2 for x in zip(*L))
    trace=sum(dot(x,x) for x in L)
    U=Cg+.5*(v*(trace+metricTauSq)+dot(Dg,Dg)/v)
    b=dot(Dg,tau)
    l=1+dot(tau,tau)
    disc=b*b-2*v*l*U
    assert U<0
    for sign in (-1,1):
        H=(b+sign*sqrt(disc))/l
        P0=-H
        rods=[-x+H*y for x,y in zip(Dg,tau)]
        assert max(abs(d+p+P0*t) for d,p,t in zip(Dg,rods,tau))<1.e-12
        assert abs(Cg+.5*(v*(trace+metricTauSq)+(P0*P0+dot(rods,rods))/v))<1.e-11
        assert abs((P0-dot(tau,rods)+sign*sqrt(disc))/v)<1.e-12
print("Free branch: original constraints and clock direction tested on 240 roots")
for r in (.35,.7,1.8):
    for scale in (.3,1.,2.,7.):
        for t in (.5,2.):
            v=(scale/r)**3
            rho=.5*((t/scale**3)**2+3*(r/scale)**2)
            U=-v*rho+1.5*v*(r/scale)**2
            assert abs(sqrt(-2*v*U)/(t/r**3)-1)<1e-9
print("Free branch: expanding chart checked for 24 load and scale settings")
