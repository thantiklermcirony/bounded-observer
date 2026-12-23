"""Full small operator tests, cut clocks, link momentum, and a physical output port."""
from math import sqrt,pi
from itertools import combinations
from fractions import Fraction as F
import numpy as np
from scipy.linalg import expm

def flow(z,A):
    return ((1-1j)*z[:,None]+(1+1j)*z[None,:])*A/2
def nz(A):return np.max(abs(A))
def reduced(m,sign):
    # Open clock deployed across 2m edges. Back of ring carries (2m-8)
    # additional static edges so 2m-4 slots of each sign are available.
    N=2*m
    R=4*m-8
    words=sorted(combinations(range(N),m),key=sum,reverse=True)
    D=len(words)
    idx={w:i for i,w in enumerate(words)}
    z=[]
    heights=[]
    for w in words:
        h=0
        d=[0]
        for j in range(N):
            h+=1 if j in w else -1
            d.append(max((j+1)%2,h))
        d.extend([j%2 for j in range(N+1,R+1)])
        heights.append(d[:-1])
        z.append(np.diff(d))
    z=np.array(z)
    heights=np.array(heights)
    assert np.all(abs(z)==1)
    n=-np.ones(R)
    n[1:N-1]=1
    n[m-1:m+1]=-1
    n*=sign
    assert sum(n)==0
    p=n+z/2
    assert np.all(p*p==1.25+z*n)
    # Deliberately enlarged ratio for a visible backreaction.
    B=1.
    nu=.004
    C=B/2-1.25*nu
    g=C/m
    rates=[g*sqrt(i*(N-i)) for i in range(N)]
    X=[np.zeros((D,D),complex) for _ in range(R)]
    active=[np.zeros_like(X[0]) for _ in X]
    nact=nidle=0
    for k,w in enumerate(words):
        for j in w:
            if not j or j-1 in w:continue
            w2=tuple(i if i!=j else i-1 for i in w)
            l=idx[w2]
            assert z[k,j-1]==-z[k,j] and z[l,j-1]==-z[l,j]
            assert np.sum(p[l]-p[k])==0
            assert np.array_equal((z[l]-z[k])/2,p[l]-p[k])
            X[j][l,k]=X[j][k,l]=rates[j]
            if heights[l,j]!=heights[k,j]:
                assert p[l,j-1]-p[k,j-1]==1 and p[l,j]-p[k,j]==-1
                active[j][l,k]=active[j][k,l]=rates[j]
                nact+=1
            else:
                assert np.array_equal(p[l],p[k])
                nidle+=1
    F0=heights*B
    chi=np.cumsum(np.r_[0.,nu*n[:-1]])
    potentials=[]
    H=sum(X)+np.diag((C+nu*p*p).sum(axis=1))
    for j in range(R):
        y=flow(z[:,j-1],X[j]/2)
        d=heights[:,j]
        vel=1j*(H*d[None,:]-d[:,None]*H)/4
        assert nz(vel-flow(z[:,j-1],active[j]/2))<1e-13
        potentials.append(np.diag(F0[:,j]+chi[j])+y)
    signed=[]
    prices=[]
    for e in range(R):
        ad=(e+1)%R
        controller=np.diag(C+nu*p[:,e]**2)+(X[e]+X[ad])/2
        assert np.linalg.eigvalsh(controller)[0]>-1e-12
        prices.append(controller)
        signed.append(flow(z[:,e],controller+(B/2)*np.eye(D)))
        assert nz(signed[-1]-potentials[ad]+potentials[e])<1e-12
    assert nz(sum(signed))<1e-12 and nz(sum(prices)-H)<1e-12
    assert nz(potentials[m]@potentials[m-1]-potentials[m-1]@potentials[m])>1e-6
    contrast=potentials[m+1]-potentials[m-1]
    tip=np.eye(D)[:,-1]
    assert nz(contrast@tip+2*sign*nu*tip)<1e-12
    before=np.eye(D)[:,-2]
    assert np.linalg.norm(contrast@before+2*sign*nu*before)>.01
    # Install a coherent counter at the final exchange. Actual output control
    # agrees with the full spectral response restricted to the apex.
    Xbit=np.array([[0,1],[1,0]])
    U=expm(-1j*(-2*sign*nu)*Xbit*33)
    Ctip=np.outer(tip,tip)
    W=np.kron(np.eye(D)-Ctip,np.eye(2))+np.kron(Ctip,U)
    Hd=W@np.kron(H,np.eye(2))@W.conj().T
    Gd=W@np.kron(contrast,np.eye(2))@W.conj().T
    assert nz(Gd-np.kron(contrast,np.eye(2)))<1e-12
    prop=expm(-1j*pi/(2*g)*Hd)
    amp=expm(-1j*pi/(2*g)*H)[-1,0]
    assert nz(prop[-2:,:2]-amp*U)<2e-11
    print("m=%d sign=%+d D=%d active=%d idle=%d tip probability %.8f detector flip if ready %.8f"%
          (m,sign,D,nact,nidle,abs(amp)**2,abs(U[1,0])**2))
    # Compare six phase laws on the same evolution. Integrate the active part
    # independently of the endpoint height, with Gauss-Legendre quadrature.
    c=heights[:,m].astype(float)
    tau=pi/(2*g)
    vals,vec=np.linalg.eigh(H)
    def state(t):
        return vec@(np.exp(-1j*vals[:,None]*np.atleast_1d(t))*np.conj(vec[0,:,None]))
    final=state(tau)[:,0]
    rise=np.dot(abs(final)**2,c)-c[0]
    nodes,weights=np.polynomial.legendre.leggauss(96)
    path=state((nodes+1)*tau/2)
    def cost(j,L,Y):
        zz=z[:,j-1]
        return ((1-1j*L)*zz[:,None]+(1+1j*L)*zz[None,:])*Y/4
    for L in (-2.,-1.,0.,.5,1.,2.):
        for j in (m-1,m+1):
            assert nz(cost(j,L,X[j])@tip)<1e-13
        q=cost(m,L,active[m])
        integral=tau/2*((path.conj()*(q@path)).sum(axis=0)@weights)
        assert abs(integral-L*rise/4)<2e-12
    # A phase-only record on each rise is equivalent to an endpoint label.
    # Build the enlarged Hamiltonian hop by hop, without using the end state.
    S=.31
    hz=np.array([1.,-1.])
    initial=np.kron(np.eye(D)[:,0],[1.,1.])/sqrt(2.)
    motor=np.kron(H,np.eye(2))
    for k,l in zip(*np.nonzero(active[m])):
        for a in range(2):
            motor[2*k+a,2*l+a]*=np.exp(-1j*S*hz[a]*(c[k]-c[l])/4)
    got=(expm(-1j*tau*motor)@initial).reshape(D,2)
    expected=final[:,None]*np.exp(-1j*S*(c[:,None]-c[0])*hz/4)/sqrt(2.)
    assert nz(got-expected)<2e-11
    assert nz((abs(got)**2).sum(axis=1)-abs(final)**2)<2e-11
    ytip=2*(got[-1,0].conjugate()*got[-1,1]).imag/(abs(got[-1])**2).sum()
    assert abs(ytip-np.sin(S*(c[-1]-c[0])/2))<2e-11
    print("Six gains. Active integral at gain 1 %.8f. Conditional qubit Y %.8f, all cut probabilities preserved."%(rise/4,ytip))
for sign in [-1,1]:reduced(4,sign)

# Count every allowable full-size hop without storing all clock states.
from math import comb
live=wait=0
for j in range(1,36):
    for k in range(j):
        left=k
        right=17-k
        if right<0 or right>35-j:continue
        count=comb(j-1,left)*comb(35-j,right)
        x=j-18
        b=2*k-j
        c=lambda i,h:max(i%2,h)
        a=c(x,b)
        u=c(x,b+2)
        l=c(x-1,b+1)
        r=c(x+1,b+1)
        assert l==r and abs(l-a)==abs(l-u)==1
        if a==u:
            wait+=count
            assert a==x%2
        else:
            live+=count
            assert u-a==2 and a==b
assert live+wait==35*comb(34,17)
print("36 slopes. Exact counts of active and idle forward transitions:",live,wait)

# Check padding with seam 18-m for every prefix pattern, while the
# original upper cap of R74 is not used at m>18.
for m in range(18,97):
    for j in range(1,2*m):
        x=j-m
        low=max(0,j-m)
        high=min(j-1,m-1)
        for k in range(low,high+1):
            b=m-18+2*k-j + 2*(18-m)
            if abs(x)>18:
                assert b+2<=18-abs(x)
                continue
            a=c(x,b);u=c(x,b+2);l=c(x-1,b+1);r=c(x+1,b+1)
            assert l==r and abs(l-a)==abs(l-u)==1
print("Lowered initial heights pass the local opposite-sign test for 79 chain lengths.")
v=F(1,100000000)
base=F(1,1024)
g=(base/2-F(5,4)*v)/18
assert g>0
for j in range(37):assert j*(36-j)<=18**2
print("Per-slot minimum controller price >=",v/4)
