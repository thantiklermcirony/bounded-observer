"""Finite current, phase and charge tests. Units use hbar = 1."""
from itertools import combinations
from math import pi, sqrt
from fractions import Fraction as Q
import numpy as np
from scipy.linalg import expm

rng = np.random.default_rng(7805)

def near(x, y, tol=1e-11):
    assert np.max(np.abs(x-y)) < tol

def comm(a, b):
    return a@b-b@a

def signed(Z,A,lam):
    return (Z@A+A@Z-1j*lam*comm(Z,A))/2

def diagphase(p, angle):
    return np.diag(np.exp(-1j*angle*np.diag(p)))

def words(length):
    return np.array([[1 if j in plus else -1 for j in range(length)]
                     for plus in combinations(range(length),length//2)],int)

def ring(length, flux):
    # All balanced slope words. Each hop conserves n and changes one
    # minus-plus pair into plus-minus. This is a diagnostic finite ring.
    w=words(length)
    idx={tuple(x):i for i,x in enumerate(w)}
    Z=[np.diag(col) for col in w.T]
    P=[z/2+n*np.eye(len(w)) for z,n in zip(Z,flux)]
    hops=[]
    for j in range(length):
        Y=np.zeros((len(w),len(w)),complex)
        for a,x in enumerate(w):
            if x[j-1]!=-1 or x[j]!=1:
                continue
            y=x.copy()
            y[j-1],y[j]=1,-1
            b=idx[tuple(y)]
            h=(.2+.4*rng.random())*np.exp(1j*rng.uniform(-pi,pi))
            Y[b,a],Y[a,b]=h,h.conjugate()
        hops.append(Y)
    A=[np.eye(len(w))+.04*p@p+(hops[j]+hops[(j+1)%length])/2
       for j,p in enumerate(P)]
    H=sum(A)
    near(comm(H,sum(P)),0)
    for j,(z,p,a) in enumerate(zip(Z,P,A)):
        assert np.linalg.eigvalsh(a)[0]>.4
        near(comm(H,p),comm(a,z))
        near(2*comm(a,p),comm(H,p))
        for lam in (-1.,.5,1.,2.):
            near(signed(z,a,lam)-signed(z,a,0),.5j*lam*comm(H,p))
        eps=1e-5
        u=diagphase(p,eps)
        near((u@a@u.conj().T-u.conj().T@a@u)/(2*eps),1j*comm(a,p),1e-9)
        near((u@H@u.conj().T-u.conj().T@H@u)/(2*eps),1j*comm(H,p),1e-9)
        near(diagphase(p,2*pi),-np.eye(len(w)))
    s=rng.normal(size=length)
    U=diagphase(sum(t*p for t,p in zip(s,P)),1.)
    B=[U@a@U.conj().T for a in A]
    for lam in (-1.,.5,1.,2.):
        near(sum(signed(z,a,lam) for z,a in zip(Z,A)),0)
        near(sum(signed(z,a,lam) for z,a in zip(Z,B)),0)
    pred=sum(np.diag(np.diag(a)) for a in A)+0j
    for j,y in enumerate(hops):
        for b,a in zip(*np.nonzero(y)):
            pred[b,a]+=y[b,a]*np.exp(-1j*(s[j-1]-s[j])*w[b,j-1])
    near(sum(B),pred)
    near(expm(-.3j*sum(B)),U@expm(-.3j*H)@U.conj().T)
    return length

count=0
for n in (4,6,8):
    for x in words(n):
        count+=ring(n,x)
print("96 balanced flux sectors,",count,"edge checks on 4, 6 and 8 sites. Ward identities and zero periods passed.")

I2=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([-1.,1.])
E=(I2+X)/2
# The two sectors have identical total P, but opposite currents.
p1=I2+Z/2
p2=-Z/2
n1=p1-Z/2
n2=p2-Z/2
assert np.all(abs(np.diag(n1))==1) and np.all(abs(np.diag(n2))==1)
near(comm(X,n1),0)
assert np.max(abs(comm(X,n2)))==2
for p in (p1,p2):
    near(p+(-p),0)
near(comm(X,p1),-comm(X,p2))
# In the switching sector even p^2 remains constant across the hop.
near(p2@p2,I2/4)
print("Momentum sectors. Current can reverse when n changes. Total charge remains zero.")

for q in range(-12,13):
    a=signed(Z,E,q)
    near(a@a,I2*((1+q*q)/4))
    assert (np.linalg.norm(a,2)<1.05)==(abs(q)<=1)
    near(np.exp(-2j*pi*q),1.)
    near(np.exp(-1j*pi*q),(-1)**q)
print("25 integer windings. The balanced bound at 1.05 retains only -1, 0 and 1.")

def active(K):
    return np.array([[0,K.conjugate()],[K,0]],complex)
def parts(lam,rho,x,y):
    return (.5*np.exp(-1j*(lam*x-rho*y)),.5*np.exp(-1j*(rho*x-lam*y)))
def pair(lam,rho,x,y):
    l,r=parts(lam,rho,x,y)
    # Positive shares with real deformation and phase, on the isolated hop.
    A=np.diag(np.exp(x*np.diag(Z)))+active(l)
    B=np.diag(np.exp(-y*np.diag(Z)))+active(r)
    assert np.linalg.eigvalsh(A)[0]>0 and np.linalg.eigvalsh(B)[0]>0
    K=np.exp(-.5j*(lam+rho)*(x-y))*np.cos(.5*(lam-rho)*(x+y))
    near(A+B-np.diag(np.diag(A+B)),active(K))
    return A+B
for k in range(240):
    x,y=rng.uniform(-1.8,1.8,size=2)
    g,rho=rng.integers(-4,5,size=2)
    pair(g,rho,x,y)
    joined=pair(1,1,x,y)
    K=np.exp(-1j*(x-y))
    near(joined-np.diag(np.diag(joined)),active(K))
    near(sum(parts(2,0,x,y)),K*np.cos(x+y))
    # Vary the decomposition invisibly. Both matrices stay positive, their
    # total is unchanged and their zero phase period fails away from x+y=0.
    u=-.2j*np.sin(x+y)
    l,r=K/2+u,K/2-u
    L=I2+active(l)
    R=I2+active(r)
    assert min(np.linalg.eigvalsh(L)[0],np.linalg.eigvalsh(R)[0])>.29
    near(L+R,2*I2+active(K))
    near((signed(Z,L,1)+signed(-Z,R,1))[1,0],-2j*u)
print("240 positive two-share pairs. Global phases, independent rivals and cancelled derivative shifts passed.")

def activeRates(lam,rho):
    theta=pi/3
    equal=pair(lam,rho,theta,theta)
    U=expm(-.5j*pi*equal)
    p=abs(U[1,0])**2
    t=pi/4
    anti=pair(lam,rho,t,-t)
    tilt=2*np.sinh(t)*Z
    # A common scalar frequency can be added to pay for this calibrated compensation.
    R=expm(-.25j*pi*(anti-tilt))
    pulse=np.diag([1.,-1j])
    U0=expm(-.25j*pi*(2*I2+X))
    q=abs((R@pulse@U0)[1,0])**2
    near(p,np.sin(pi/2*np.cos((lam-rho)*theta))**2)
    near(q,(1+np.sin((lam+rho)*t))/2)
    return np.array([p,q])
tests=[(1,1),(-1,-1),(1,0),(-1,0),(2,0),(-2,0),(0,0)]
expected=[(1,1),(1,0),(.5,(1+sqrt(.5))/2),(.5,(1-sqrt(.5))/2),(.5,1),(.5,0),(1,.5)]
for (g,r),ans in zip(tests,expected):
    a=activeRates(g,r)
    near(a,ans)
    print("own %+d cross %+d, equal %.8f, opposed %.8f"%(g,r,*a))
gap=min(max(abs(x-y) for x,y in zip(a,b)) for a,b in combinations(expected,2))
assert gap>.14
# Exact check of the finite inference margins. The full-turn chord is at most
# 1/50, and drift in angle per unit dial over each sweep is at most 1/200.
err=Q(1,200)
turn=Q(1,50)
d=err+turn/4
assert d==Q(1,100)
assert Q(22,7)*(d+err)<Q(1,20)
assert 4*Q(21,20)**2-1 < (2-d)**2
print("At drift 0.005, turn chord <=0.02, half-turn chord >0.05 and norm <=1.05, |gain| within 0.01 of 1.")

def phase(t):
    return t-np.sin(12*t)/24
for t in np.arange(-24,25)*pi/12:
    near(np.exp(-1j*phase(t)),np.exp(-1j*t))
h=1e-6
near(phase(h)/h,.5,1e-9)
assert abs(phase(2*pi/24)-2*phase(pi/24))>.08
print("Nonlinear compact rival matches the pi/12 grid, has slope 1/2 and fails addition.")

# Conditional phase on one arm of a reference qubit. Compare a persistent
# orientation across the two quarter turns with independent redraws.
def reference(p,shared):
    state=np.array([1.,1.])/sqrt(2.)
    total=0
    for s,ps in [(1,p),(-1,1-p)]:
        for t,pt in ([(s,1.)] if shared else [(1,p),(-1,1-p)]):
            a=np.diag([1,np.exp(-1j*pi*s/2)])
            b=np.diag([1,np.exp(-1j*pi*t/2)])
            total+=ps*pt*abs(state@(b@a@state))**2
    return total
for p in np.arange(17)/16:
    near(reference(p,True),0)
    near(reference(p,False),(1-(2*p-1)**2)/2)
print("Hidden sign, p(+)=3/4. Return probability %.3f persistent, %.3f redrawn."%
      (reference(.75,True),reference(.75,False)))
