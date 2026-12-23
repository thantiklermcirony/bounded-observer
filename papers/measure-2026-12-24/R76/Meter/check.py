"""Rigorous transfer intervals and an independent smaller experiment for R76."""
from math import factorial, pi
from fractions import Fraction as F
from flint import ctx,arb
import numpy as np
from scipy.linalg import expm, eigh_tridiagonal
from itertools import combinations
ctx.prec=1250

def ball(x):
    return arb(x.numerator)/x.denominator

def rank(a,b,survive=False):
    # c[j] is the walk sum divided by monotone path weight, scaled by b^((n-j)/2).
    N=324
    w=[(j+1)*(N-j)*b for j in range(N)]
    w[0 if survive else -1]=a*N
    end=0 if survive else N
    u=arb(1)/18 if survive else arb.pi()/2
    steps=128 if survive else 1580
    assert 0<a<=b
    bound=(N*u)**(steps+1)/factorial(steps+1)
    assert bound<arb('1e-45')
    vals=[0]*(N+2)
    vals[0]=1
    w.append(0)
    # Two parities updated in place. The last array cell remains a zero boundary.
    p=arb(0)
    term=arb(1) if survive else u**N*(arb(a)/b).sqrt()
    for n in range(steps+1):
        if n>=end and (n-end)%2==0:
            p+=term*vals[end]
            term*=(-u*u)/(b*(n+1)*(n+2))
        for j in range((n+1)%2,min(N,n+1)+1,2):
            vals[j]=vals[j-1]+w[j]*vals[j+1]
    assert p.rad()<arb('1e-36')
    p+=arb(0,bound)
    assert p>0
    A=np.sqrt(np.arange(1,N+1)*np.arange(N,0,-1).astype(float))
    A[0 if survive else -1]*=np.sqrt(a/b)
    eig,V=eigh_tridiagonal(np.zeros(N+1),A)
    assert abs((V[0]*V[end])@np.exp(-1j*eig*float(u))-float(p))<5e-11
    return p*p

B=F(1,1024)
b=F(21,100000)
nu=F(1,10**8)
C=B/2-b-5*nu/4
g=C/2
time=9*arb.pi()/ball(g)
eps=4*ball(nu)*time
assert time<203217 and eps<arb('0.008129')
print('Funded central rate',g,'query time',time.str(12),'state distance <=',eps.str(10))
p0=1-eps**2
assert p0>arb('.999933')
print('No active probe, completion > 0.999933')
def enclosed(a,b):
    p=rank(a,b)
    miss=(1-p).sqrt()
    assert miss>eps
    lo=1-(miss+eps)**2
    hi=1-(miss-eps)**2
    print('r^2 =',str(F(a,b)),'ideal',p.str(14),'lower',lo.str(12),'upper',hi.str(12))
    return lo,hi
one=enclosed(4,5)
pair=enclosed(1,2)
twice=enclosed(1,5)
idle=rank(4,9,True)
assert arb('.66657084')<idle<arb('.66657085')
err=ball(4*nu/g)
assert err<arb('0.000288')
assert (arb(1)/2).exp()<arb(5)/3
print('Idle calibration, P(still at start) ideal',idle.str(12),'absolute feedback allowance',err.str(10))
print('Clock with two probes, ready probability bounds',((p0+pair[0])/2).str(12),((1+pair[1])/2).str(12))
print('Minimum conditional Bell fidelity',(p0/(p0+pair[1])).str(12))
print('Minimum conditional Pauli sum',(4*p0/(p0+pair[1])-1).str(12))
print('Minimum per-launch witness',(p0-pair[1]).str(12))

assert one[0]>arb('.9751') and one[1]<arb('.9800')
assert pair[0]>arb('.8200') and pair[1]<arb('.8336')
assert 2*p0/(p0+pair[1])>arb('1.0907')
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])
I=np.eye(2)
Y1,Y2=np.kron(Y,I),np.kron(I,Y)
def small(sign):
    # All 70 legal cuts for 8 slopes in the basis with old data gates removed.
    m=4
    words=sorted(combinations(range(2*m),m),key=sum,reverse=True)
    N=len(words)
    ix={w:i for i,w in enumerate(words)}
    base=np.arange(2*m+1)%2
    heights=np.array([np.maximum(base,np.r_[0,np.cumsum([1 if j in w else -1 for j in range(2*m)])]) for w in words])
    z=np.diff(heights,axis=1)
    n=np.array([-1,1,1,-1,-1,1,1,-1])*sign
    h=[np.zeros((N,N)) for _ in range(2*m)]
    for a,w in enumerate(words):
        for j in w:
            if j and j-1 not in w:
                v=tuple(x if x!=j else j-1 for x in w)
                r=ix[v]
                h[j][r,a]=h[j][a,r]=np.sqrt(j*(2*m-j))/m
    assert h[m][1,0]==h[m][-1,-2]==1.
    assert (z[[0,1,-2,-1],m-1]==[-1,-1,-1,1]).all()
    nu0=.015
    V=np.diag(nu0*(z@n))
    H0=sum(h)+V
    edges=np.arange(len(h))
    for gain in (0.,1.,-1.,2.):
        for kind in ('first','one','two'):
            first=kind=='first'
            M=Y1/2 if kind!='two' else (Y1+Y2)/2
            a,r=(0,1) if first else (N-2,N-1)
            z0=z[a,m-1]
            z1=z[r,m-1]
            c=(z1+z0)/2-1j*gain*(z1-z0)/2
            K=np.linalg.inv(np.eye(4)-c*M)
            q=c*K/2
            assert np.max(abs(K-np.eye(4)-M@q-q@M))<1e-13
            A=np.kron(H0,np.eye(4)).astype(complex)
            ia,ir=slice(4*a,4*a+4),slice(4*r,4*r+4)
            A[ir,ia]=K
            A[ia,ir]=K.conj().T
            assert np.linalg.norm(K,2)<2.0000000001
            hats=[]
            for j in edges:
                hp=np.kron(h[j],np.eye(4)).astype(complex)
                if j==m:
                    hp[ir,ia]=K
                    hp[ia,ir]=K.conj().T
                hats.append(hp)
            def signed(e,block):
                zz=z[:,e].repeat(4)
                return ((1-1j*gain)*zz[:,None]+(1+1j*gain)*zz[None,:])*block/2
            chi=nu0*np.cumsum(np.r_[0,n[:-1]])
            B0=4+2*1.25*nu0
            pots=[np.diag((B0*heights[:,j]+chi[j]).repeat(4))+signed(j-1,hats[j]/2) for j in edges]
            S=np.zeros_like(A)
            for j in edges:
                ad=(j+1)%len(h)
                slot=np.diag((2+nu0*(n[j]+z[:,j]/2)**2).repeat(4))+(hats[j]+hats[ad])/2
                S+=slot
                price=slot+np.eye(4*N)*B0/2
                assert np.max(abs(pots[ad]-pots[j]-signed(j,price)))<1e-12
            assert np.max(abs(S-A-len(h)*np.eye(4*N)*B0/2))<1e-12
            if first:
                state=np.kron([1,1j],[1,0])/np.sqrt(2.)
                initial=np.kron(np.eye(N)[0],state)
                final=expm(-1j*A)@initial
                ref=H0.copy()
                ref[0,1]=ref[1,0]=2/3
                assert np.max(abs(final-np.kron(expm(-1j*ref)[:,0],state)))<2e-11
                continue
            def amp(scale,t):
                ref=H0.copy()
                ref[-1,-2]=ref[-2,-1]=scale
                return expm(-1j*t*ref)[-1,0]
            for t in (4.3,2*pi,7.8):
                u=expm(-1j*t*A)[-4:,0]
                if kind=='one':
                    rho=gain/2
                    expect=np.array([1.,0.,rho,0.])/np.sqrt(1+rho**2)
                    assert np.max(abs(u-amp(1/np.sqrt(1+rho**2),t)*expect))<2e-11
                else:
                    p=abs(amp(1,t))**2
                    pr=abs(amp(1/np.sqrt(1+gain**2),t))**2
                    ready=np.vdot(u,u).real
                    assert abs(ready-(p+pr)/2)<2e-11
                    proj=abs(u[0]+u[-1])**2/2
                    assert abs(proj-p/2)<2e-11
                    witness=np.kron(X,X)-np.kron(Y,Y)+np.kron(Z,Z)
                    assert abs(np.vdot(u,witness@u)-ready-p+pr)<2e-11
                    if gain==1 and t==2*pi:
                        print("Small clock sign %d: P0 %.8f, Ppair %.8f, F %.8f"%(sign,p,ready,proj/ready))
for sign in (-1,1):small(sign)
print("24 direct 280-state generators, all slots and signed matrix entries passed. 48 active time tests plus 8 idle controls.")
