"""R398. Synthetic checks of Price and Imperfect. No physical input."""
import os
for k in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[k]="1"
import numpy as np
from math import pi,exp,sinh,log,sqrt
from functools import lru_cache


@lru_cache(None)
def hermite(L,a):
    j=np.arange(1,L)
    h=2*pi*a/L
    alpha=-log(L*(-np.expm1(-h))/(-np.expm1(-L*h)))/a
    b=-log(L*h/(-np.expm1(-L*h)))/a
    t=alpha+2*pi*np.arange(L)/L
    c=sinh(pi*a)/(L*sinh(pi*a/L))
    def matrix(x):
        y=np.outer(x,j)
        return np.column_stack((np.ones(len(x)),np.cos(y),np.sin(y)))
    y=np.outer(t,j)
    deriv=np.column_stack((np.zeros(len(t)),-j*np.sin(y),j*np.cos(y)))
    A=np.vstack([matrix(t),deriv])
    f=np.r_[np.exp(-a*t)+a*t,a*(1-np.exp(-a*t))]
    sol=np.linalg.solve(A[:-1],f[:-1])
    assert np.max(abs(A@sol-f))<2.e-10
    assert abs(sol[0]-(1+log(c)))<1.e-10 and b<alpha<b+2*pi/L
    size=np.sum(np.hypot(sol[1:L],sol[L:]))
    grid=b+np.arange(8193)*(2*pi/8192)
    assert min(np.exp(-a*grid)+a*grid-matrix(grid)@sol)>-2.e-9
    return c,size,t,sol


def cost(L,a):
    c,A,t,sol=hermite(L,a)
    return log(L*c),A


def stable(C,A,d,delta):
    b=delta*exp(-C)
    M=A-log(b)
    return C+log(1-delta)+log(b)/(1-b)*(A+2*M)*d


def test_dist(L,a,rng):
    c,_,t,_=hermite(L,a)
    for j in range(12):
        m=L+j%4
        x=rng.uniform(-1,1)+np.arange(m)*2*pi/m
        if j>2:
            x+=2*pi*rng.integers(-2,3,m)
        assert max(abs(np.mean(np.exp(1j*x*k))) for k in range(1,L))<2.e-12
        assert np.exp(-a*(x-x.mean())).mean() >= c-1.e-9
    # No prescribed grid. A unitary shifts the first L-1 columns then mixes the rest.
    for m in [L+2,L+5]:
        u=np.zeros((m,m),complex)
        u[1:L,:L-1]=np.eye(L-1)
        d=m-L+1
        q,_=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
        u[np.r_[0,L:m],L-1:]=q
        lam,V=np.linalg.eig(u)
        assert np.linalg.norm(V.conj().T@V-np.eye(m))<1.e-9
        x=np.angle(lam)
        p=abs(V[0])**2
        assert max(abs(p@np.exp(1j*x*k)) for k in range(1,L))<1.e-9
        assert p@np.exp(-a*(x-p@x))>c-1.e-9


def test_state(L,a,scale,rng):
    # Spectral basis, two disjoint clock ladders of different offsets.
    C,A=cost(L,a)
    offsets=np.array([-.35,.35])
    e0=2*pi*(np.arange(L)-(L-1)/2)/L
    x=np.r_[e0+offsets[0],e0+offsets[1]]
    p=np.exp(-a*offsets);p/=sum(p)
    n=len(x)
    W=np.kron(np.eye(2),np.ones((L,1))/sqrt(L))
    if scale>0:
        W+=scale*rng.normal(size=W.shape)
        W,_=np.linalg.qr(W)
    P=W@W.T
    mu=np.sum(x[:,None]*W**2,axis=0)
    Z=np.exp(-a*x).sum()
    D=log(Z)+a*(mu@p)+p@np.log(p)
    visits=[np.exp(-1j*x*k)[:,None]*W for k in range(L)]
    errs=np.array([[np.linalg.norm(P@v)**2 for v in z.T] for z in visits[1:]])
    d=sum(np.sqrt(errs@p))
    dr=np.sqrt(errs).sum(axis=0)
    assert dr@p<=d+1.e-12
    delta=.03
    b=delta*np.exp(-C)
    M=A-log(b)
    R=np.eye(n)
    first=np.zeros((n,n),complex)
    total=0.
    for z in visits:
        w=R@z
        first+=w@w.conj().T
        R=R@(np.eye(n)-z@z.conj().T)
        y=np.exp(-a*x)
        for i in range(2):
            v=z[:,i]
            u=w[:,i]
            assert np.linalg.norm(u-v)<=dr[i]+1.e-9
            J=(1-delta)*(y@abs(u)**2)+(delta/L)*(y@abs(v)**2)
            total+=J
            floor=max(b,(1-delta)*(1-(A+2*M)*dr[i]))
            assert J>=exp(C-a*mu[i])/L*floor-2.e-9
    assert np.linalg.norm(np.eye(n)-first-R@R.conj().T)<1.e-9
    assert total<=Z+1.e-8 and D>=stable(C,A,d,delta)-2.e-9
    if not scale:
        assert abs(C-D)<1.e-9
    return d,D,stable(C,A,d,delta)


if __name__=="__main__":
    rng=np.random.default_rng(398)
    print("L, a, price, harmonic coefficient sum, imperfect certified price at e_k<=1e-8")
    count=0
    for L in (2,3,4,5,8,11,17):
        for a in (.05,.3,1.,2.5):
            test_dist(L,a,rng)
            for scale in (0.,.00001,.0002,.01,.5):
                test_state(L,a,scale,rng)
            C,A=cost(L,a)
            estimate=max(stable(C,A,(L-1)*1.e-4,d) for d in np.linspace(.001,.9,900))
            if L in (3,5,11):
                print("%2d %4.2f %.7f %.7f %.7f"%(L,a,C,A,max(0,estimate)))
            count+=1
    print(count,"minorants,",14*count,"spectral laws,",5*count,"mixed launches passed.")
