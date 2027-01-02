"""Dense finite controls for Repeat.md and Selection.md. No fitted inputs."""
import numpy as np
from math import pi
rng=np.random.default_rng(583103)
dag=lambda x:x.conj().T
def unitary(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def weights(r,d):
    v=r**np.arange(d)
    return v/v.sum()
def cap(r,d):
    return 1-weights(r,d)[-1]
def canonical(d,m):
    H=np.zeros((2*d,2*d),complex)
    for j in range(1,d):
        H[d+j-1,d+j-1]=H[j,j]=m*j-.5
        H[d+j-1,j]=H[j,d+j-1]=.5
    H[-1,-1]=m*d-1
    return H
def checknear(a,b):
    assert np.max(np.abs(a-b))<2e-9,(a,b)
def observe(H,s,r,d):
    n=len(s)
    rho=np.kron(np.diag([1,r])/(1+r),s)
    checknear(H@rho,rho@H)
    e,v=np.linalg.eigh(H)
    B=((v*np.exp(-1j*pi*e))@dag(v))[:n,n:]
    checknear(s@B,r*B@s)
    p=[]
    x=s.copy()
    for j in range(d+1):
        p.append(x.trace().real)
        x=B@x@dag(B)
    mu=np.trace(s@(H[n:,n:]-H[:n,:n])).real
    return np.array(p),mu,B
# Densely disguise the ladder, including carriers with overlapping populations.
# Energies in units pi/T. Silent clocks need not be slow or thermal.
cases=0
for d in range(2,8):
    for m in (2,3,6):
        for r in (.29,.5,.92):
            for spec in ((1,), (1,r,r**d), (1,r**d,r**d,1)):
                b=weights(r,d)
                k=len(spec)
                F=np.diag(rng.uniform(-50,50,k))
                s=np.kron(np.diag(b),np.diag(spec)/sum(spec))
                H=np.kron(canonical(d,m),np.eye(k))+np.kron(np.eye(2*d),F)
                v=unitary(k*d)
                V=np.kron(np.eye(2),v)
                p,mu,B=observe(V@H@dag(V),v@s@dag(v),r,d)
                checknear(p,[sum(b[:d-j]) for j in range(d+1)])
                checknear(mu,m-1+(1+r)*cap(r,d)/2)
                checknear(np.linalg.matrix_rank(B,tol=1e-7),(d-1)*k)
                checknear(np.linalg.matrix_power(B,d),0)
                cases+=1
print('Optimal disguised ladders including label collisions and silent clocks',cases)
# Arbitrary motion within each constant-population subspace.
ncase=0
for _ in range(250):
    r=rng.uniform(.35,.95)
    z=rng.integers(0,6,size=rng.integers(3,15))
    a=r**z
    labels=np.r_[z,z+1]
    H=np.zeros((len(labels),)*2,complex)
    for t in set(labels):
        ii=np.flatnonzero(labels==t)
        v=unitary(len(ii))
        H[np.ix_(ii,ii)]=(v*rng.uniform(-4,4,len(ii)))@dag(v)
    p,_,_=observe(H,np.diag(a/a.sum()),r,7)
    for d in range(2,8):
        A=np.cumsum(np.r_[0,r**(-np.arange(d))])
        x=p[:d+1]
        assert p[1]<=cap(r,d)+(1-cap(r,d))*p[d]+1e-10
        assert min(x-1+(1-p[1])*A)>-1e-9
        assert max(x-p[d]-(1-p[1])*(A[-1]-A))<1e-9
        assert max(abs(x-1+A/A[-1]))<=p[d]+A[-1]*abs(p[1]-cap(r,d))+1e-9
        ncase+=1
print('Consecutive-record inequalities on random stationary evolutions',ncase)
# Pairs of exact passive generators with slightly imperfect pulse transfer.
# Vary the width down within [mj-1,mj] to maintain global m-passivity.
ncase=0
for d in range(2,8):
    for m in (1,2,4):
        for r in (.35,.5,.81):
            for eps in (.0005,.003,.01):
                b=weights(r,d)
                H0=canonical(d,m)
                H=H0.copy()
                for j in range(1,d):
                    y=1-eps*rng.random()
                    a=.5+eps*rng.uniform(-1,1)
                    v=np.sqrt([a,1-a])
                    ii=[d+j-1,j]
                    H[np.ix_(ii,ii)]=(m*j-1)*np.eye(2)+y*np.outer(v,v)
                p,mu,_=observe(H,np.diag(b),r,d)
                assert p[1]>cap(r,d-1)
                u=np.sqrt((cap(r,d)-p[1])/b[:-1])
                L=pi-2*np.arcsin(u)
                l=(1-u)/2
                E=mu*pi-(m-1)*max(L)-(1+r)*sum(b[:-1]*L*l)
                assert E>=0
                C=(m-1)*(pi-max(L))+E/b
                V=pi-L+E/((1+r)*b[:-1]*l)
                bound=sum(C)+sum(V)+pi*max(np.sqrt((1-np.sqrt(1-u**2))/2))
                delta=pi*np.linalg.norm(H-H0,ord=2)
                assert 0<delta<=bound+1e-10
                ncase+=1
print('Size-bounded generator perturbations within the proved envelope',ncase)
# Invisible in the limit in measured probabilities, never in operator norm.
r=.5
m=2
d=3
H=np.zeros((4*d,4*d),complex)
ii=[*range(d),*range(2*d,3*d)]
H[np.ix_(ii,ii)]=canonical(d,m)
H[3*d:,3*d:]=m*np.eye(d)
sv=np.linalg.svd(H[:2*d,2*d:],compute_uv=False)
svstar=np.linalg.svd(np.kron(canonical(d,m)[:d,d:],np.eye(2)),compute_uv=False)
checknear(max(abs(svstar-sv)),.5)
for eps in (.01,1e-5,1e-8):
    p,mu,_=observe(H,np.diag(np.r_[(1-eps)*weights(r,d),np.ones(d)*eps/d]),r,d)
    checknear(p[1],(1-eps)*6/7)
    checknear(p[d],0)
    checknear(mu,(1-eps)*23/14+eps*m)
    print('Rare weight %.1e, p=%.10f, mean/w=%.10f, norm gap/w >= 0.5'%(eps,p[1],mu))
