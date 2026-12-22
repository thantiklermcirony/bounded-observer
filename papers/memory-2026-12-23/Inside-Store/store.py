"""Reproduce the finite apparatus tests. No data files or random physical readings."""
import itertools as it
import numpy as np
from math import sqrt,pi,log,ceil
from fractions import Fraction as F

if not __debug__:raise RuntimeError('Enable assertions')
def check(x,y=0,tol=2e-11):
    err=np.max(np.abs(np.asarray(x)-np.asarray(y)))
    assert err<=tol,err
def adj(U):return U.conj().T
def evolve(A,t):
    z,V=np.linalg.eigh(A)
    return (V*np.exp(-1j*z*t))@adj(V)
def randH(n):
    R=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return (R+adj(R))/2
def op(X):return np.linalg.norm(X,ord=2)
def expectation(A,rho):return np.einsum('ij,ji->',A,rho).real
def alarm(V,X,B):return np.linalg.norm((V@X-X@V)@B)**2/4
rng=np.random.default_rng(281227)
kron=np.kron
I=np.eye
print('Design calculations only / no measured counts')
# System has two copies of each energy for a noncommuting pair of generators.
# The common exchange uses the first factor and the bit, leaves the second alone.
P=np.diag([0.,1.])
K=kron(I(4),P)
X=I(8)
for j in range(2):
    l,r=2*j+1,4+2*j
    X[[l,r]]=X[[r,l]]
for _ in range(120):
    B=randH(8)
    B/=np.linalg.norm(B)
    H,G=[kron(kron(P,I(2))+kron(I(2),randH(2)),I(2)) for _ in range(2)]
    assert op(H@G-G@H)>1e-7
    t,r=rng.uniform(-3,3,2)
    A=alarm(evolve((r-1)*K,t),X,B)
    for U in [H,G]:
        check(alarm(evolve(U+r*K,t),X,B),A)
        check(alarm(evolve(U+K,t),X,B))
    if abs((1-r)*t)<=pi:assert A <= np.sin((1-r)*t/2)**2+1e-11
    Y=evolve(randH(8),0.006)
    W=Y@X@adj(Y)
    def eps(U):return op((U+K)@W-W@(U+K))
    spread=abs(sqrt(alarm(evolve(H+r*K,t),W,B))-sqrt(alarm(evolve(G+r*K,t),W,B)))
    assert spread <= abs(t)*(eps(H)+eps(G))/2+1e-11
print('120 noncommuting common-device comparisons and perturbations match')
words=[''.join(z) for z in it.product('012',repeat=3)]
pairs=[('011','002'),('101','020'),('110','200'),('111','012'),
       ('112','022'),('121','202'),('211','220')]
assert len(set(it.chain.from_iterable(pairs)))==14
u=np.array([25,20,16])
mass=np.array([np.prod([u[int(z)] for z in w]) for w in words])
assert mass.sum()==61**3
a=F(int(sum(mass[words.index(l)] for l,r in pairs)),61**3)
assert a==F(57200,226981)
g=1/(2*sqrt(3))
J=np.zeros((54,54))
D=kron(I(27),I(2)-P)
rho=kron(np.diag(mass/61**3),P)
for l,r in pairs:
    L,R=words.index(l),words.index(r)
    assert mass[L]==mass[R]
    J[2*L+1,2*R]=J[2*R,2*L+1]=g
def device(e):
    levels=[0,1,e]
    E=np.array([sum(levels[int(z)] for z in w) for w in words])
    for l,r in pairs:check(E[words.index(r)]-E[words.index(l)],e-2)
    return kron(np.diag(E),I(2))+kron(I(27),P)+J
C=g*np.array([[0.,1.],[1.,0.]])
TC=kron(C,I(2))+kron(I(2),C)
initial=kron(rho,kron(I(2)-P,I(2)-P))
reads=[kron(D,I(4)),kron(I(54),kron(P,I(2))),kron(I(54),kron(I(2),P)),
       kron(I(54),kron(P,P)),kron(I(54),I(4)-kron(I(2)-P,I(2)-P)),kron(J,I(4))]
print('Left mass',a,'=',f'{float(a):.10f}')
for e in [2,3]:
    H=kron(device(e),I(4))+kron(I(54),TC)
    z,V=np.linalg.eigh(H)
    # Only occupied columns needed for propagating this initial density.
    cols=np.diag(initial)>0
    A=adj(V)[ :,cols]*np.sqrt(np.diag(initial)[cols])
    def state(x):
        vec=V@(np.exp(-1j*z*x/g)[:,None]*A)
        return vec@adj(vec)
    check(state(0),initial)
    check(state(pi),initial)
    def values(r):return np.array([expectation(o,r) for o in reads])
    def verify_mix(weights,phases):
        mix=sum(w*state(x) for w,x in zip(weights,phases,strict=True))
        d,m,m2,q,b,j=values(mix)
        s=np.sin(phases)**2
        check([m,m2,q,b],[weights@s,weights@s,weights@(s*s),2*m-q])
        check(d,float(a)*(m if e==3 else m-q))
        check(d-float(a)*b/2,(2*e-5)*float(a)*q/2)
        check(j+(e-3)*d)
        assert q+2e-11>=m*m
        if d>1e-8:check(3-j/d,e,1e-8)
        return mix
    for _ in range(12):
        verify_mix(rng.dirichlet(np.ones(8)),rng.uniform(0,20,8))
    mix=verify_mix(np.ones(17)/17,pi*np.arange(17)/17)
    check(H@mix-mix@H)
    check(mix,V@((adj(V)@initial@V)*(abs(z[:,None]-z[None,:])<1e-9))@adj(V))
    d,m,_,q,b,j=values(mix)
    check([m,q,d],[0.5,0.375,float(a)/(2 if e==3 else 8)])
    print('216-state stationary mixture, e =',e,'M Q D J score',
          ' '.join(f'{x:.10f}' for x in [m,q,d,j,d-float(a)*b/2]))

# The two-copy reduction. Initial bit 1 with probability b.
def flip(n,x,z):
    A=np.zeros((n,n))
    A[x,z]=A[z,x]=1
    return A
T=flip(18,2*(3+1)+1,2*2)
local=kron(kron(flip(3,0,1),flip(3,1,2)),flip(2,0,1))
pop=kron(I(9),I(2)-P)
p=u/61
a2=F(400,3721)
def two(e,gap,gain,blank=1,hidden=0):
    lev=np.array([0,1,e])
    energies=np.add.outer(lev,lev).ravel()
    H=kron(np.diag(energies),I(2))+gap*kron(I(9),P)+gain*T
    H[4,4]+=hidden
    init=kron(np.diag(kron(p,p)),np.diag([1-blank,blank]))
    return H,init
def run(e,gap,gain,t,blank=1,hidden=0):
    H,init=two(e,gap,gain,blank,hidden)
    V=evolve(H,t)
    diff=V@init@adj(V)-init
    d,y=expectation(pop,diff),expectation(T,diff)
    check(y,expectation(local,diff))
    check((e-2-gap+hidden)*d+gain*y)
    omega=np.hypot(gain,(e-2-gap+hidden)/2)
    check(d,float(a2)*(2*blank-1)*(gain*np.sin(omega*t)/omega)**2)
    return d,y
for e in [2,3]:
    H,init=two(e,0,g,0.5)
    check(H@init-init@H)
    z,V=np.linalg.eigh(two(e,0,g)[0])
    diag=V@((adj(V)@two(e,0,g)[1]@V)*(abs(z[:,None]-z[None,:])<1e-9))@adj(V)
    d,y=expectation(pop,diag),expectation(local,diag)
    check([d,y],[float(a2)/(2 if e==2 else 8),-(e-2)*d/g])
    print(f'18-state dephased, e = {e} transfer {d:.10f} correlation {y:.10f} inferred {2-g*y/d:.10f}')
for _ in range(540):
    e=rng.uniform(1,4)
    gain=rng.uniform(0.05,2)
    gap=rng.uniform(-0.5,1.5)
    blank=rng.uniform(0.55,1)
    t=rng.uniform(0,15)
    d,y=run(e,gap,gain,t,blank)
    if d>1e-6:check(2+gap-gain*y/d,e,1e-8)
    check(run(e,gap,gain,t,0.5))
    check(run(e,0,gain,t),run(e+1,1,gain,t))
    check(run(e,0,gain,t),run(e+1,0,gain,t,hidden=-1))
print('540 settings match. Mixed memory is blind. Unit hidden shift or bit gap can mask unit residual.')
# A population alias with a frequency ratio of 3/2 at a positive clock reading.
def alias(x):return (np.sin(1.5*x)/1.5)**2-np.sin(x)**2
l,r=pi/2,pi
for _ in range(65):
    m=(l+r)/2
    if alias(m)<0:l=m
    else:r=m
check(alias(l))
e=2+sqrt(5)*g
d0,y0=run(2,0,g,l/g)
d1,y1=run(e,0,g,l/g)
assert d0>1e-4 and abs(y1-y0)>1e-4
check(d0,d1)
print(f'Population alias at gt = {l:.9f}, e = 2 or {e:.9f}, transfer {d1:.9f}, correlation {y0:.9f} vs {y1:.9f}')
# Use a physical bit flip for the reversed probe; keep the original K.
B=kron(I(9),flip(2,0,1))
for _ in range(300):
    e=rng.uniform(1,4)
    k=rng.uniform(-1,2)
    gain=rng.uniform(0.09,1.2)
    a1,y=run(e,k,gain,rng.uniform(0.2,10))
    H,init=two(e,k,gain)
    Hr=H-gain*T+gain*(B@T@B)
    U=evolve(Hr,rng.uniform(0.2,10))
    diff=U@(B@init@B)@adj(U)-B@init@B
    b=expectation(I(18)-pop,diff)
    z=expectation(local,diff)
    check((e-2+k)*b+gain*z)
    check(gain*(y*b+z*a1)+2*(e-2)*a1*b)
    if min(a1,b)>1e-6:check(2-gain*(y/a1+z/b)/2,e,1e-8)
print('300 reversed probes match with fixed splitting, fixed coupling and unequal exposure times')
# At v=0 an unequal gain produces a spurious residual when k is nonzero.
a1,y=run(2,1,g,1)
b,z=run(2,-1,2*g,1)
check(g*(y/a1+z/b)/2,0.25)
print('Gain drift control, v = 0 fitted as -0.25 if the reversed coupling doubles')
# Three single-copy energies from two probes with fixed independent k and g.
for _ in range(150):
    E=rng.uniform(-4,4,3)
    for i in [1,2]:
        k=0.7
        F1=flip(6,1,2*i)
        H=kron(np.diag(E),I(2))+k*kron(I(3),P)+g*F1
        U=evolve(H,rng.uniform(0.2,6))
        R=U@kron(np.diag(p),P)@adj(U)
        d=expectation(kron(I(3),I(2)-P),R)
        if d>1e-7:check(k-g*expectation(F1,R)/d,E[i]-E[0],1e-8)
print('300 single-copy star probes match')
# Recover all gaps in units of an unknown common splitting; gain differs per edge.
for _ in range(120):
    E=rng.uniform(-4,4,4)
    k=rng.uniform(0.3,1.1)
    p4=np.array([8.,4.,2.,1.])/15
    for i in [1,2,3]:
        gain=rng.uniform(.2,1.8)
        ratios=[]
        for init in [1,0]:
            f=flip(8,init,2*i+1-init)
            H=kron(np.diag(E),I(2))+k*kron(I(4),P)+gain*f
            U=evolve(H,rng.uniform(.2,.4))
            initial_bit=P if init else I(2)-P
            R=U@kron(np.diag(p4),initial_bit)@adj(U)
            d=expectation(kron(I(4),I(2)-initial_bit),R)
            assert d>1e-6
            ratios.append(expectation(f,R)/d)
        x,z=ratios
        check(-(x+z)/(x-z),(E[i]-E[0])/k,1e-8)
print('360 two-orientation probes with edge-dependent gains match in common bit units')
alpha=0.01
n=ceil((1+float(a)/2)**2*log(1/alpha)/(2*(float(a)*3/16)**2))
print('Two-clock fixed sign bound for Q >= 3/8, alpha = 0.01, n =',n)
print('Two-copy local correlation, 1% two-sided half-width below half the e = 3 signal, n =',
      ceil(2*log(2/alpha)/(float(a2)*sqrt(3)/8)**2))
