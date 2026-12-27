"""Finite records, trace, geometry of expectations and entropy per visibility."""
from itertools import product
import math
import numpy as np
pi=np.pi
rng=np.random.default_rng(841278)
def check(x,y,tol=2e-10):
    assert np.max(np.abs(np.asarray(x)-np.asarray(y)))<tol,(x,y)
def drive(n,t):return np.exp(-1j*np.arange(n)*t)
def shift(n):return np.roll(np.eye(n),1,axis=0)
def loss(values):return max(float(np.max(1-values.real)),0.)
trials=0
for n in range(2,33):
    v=shift(n)
    x=np.sqrt(2/n)*np.sin(pi*np.arange(n)/n)
    x[0]=0
    check(np.dot(x,x),1.)
    for t in [0.,pi/n,2*pi/n,*rng.uniform(0,2*pi,12)]:
        u=drive(n,t)
        z=np.exp(1j*t)
        w=u.conj()[:,None]*v*u[None,:]
        C=w@v.T
        check(np.vdot(x,w@x),z*np.cos(pi/n))
        check(np.trace(w),np.trace(v))
        check(np.linalg.det(C),1.)
        check(np.vdot(x,C@x),z)
        check(np.trace(C)/n,z*(1+(np.exp(-1j*n*t)-1)/n))
        shifts=np.array([np.roll(x,j) for j in range(n)])
        avg=np.einsum('ij,jk,ik->',shifts,C,shifts)/n
        check(avg,np.trace(C)/n)
        if t==pi/n:
            check(loss(np.trace(C)/n/z),2/n)
            check(np.linalg.norm(C-z*np.eye(n),2),2.)
        trials+=1
print(trials,"visible circles, scalar-loop counterexamples and shifted-state averages.")
def stats(nodes,t):
    v=t*nodes
    a=v.max()
    w=np.exp(v-a)
    return np.dot(w,nodes)/w.sum(),np.log(w.mean())+a,w/w.sum()
def gibbs(nodes,r):
    assert 0<=r<nodes.max()
    a=0.;b=1.
    while stats(nodes,b)[0]<r:b*=2
    for _ in range(66):
        mid=(a+b)/2
        if stats(nodes,mid)[0]<r:a=mid
        else:b=mid
    mean,logZ,p=stats(nodes,b)
    check(mean,r)
    info=b*r-logZ
    positive=p>0
    check(np.log(len(p))+np.sum(p[positive]*np.log(p[positive])),info)
    return info,p,b
def phases(n):return 2*pi*np.arange(n)/n
def path(n):return np.cos(pi*(np.arange(n)+1)/(n+1))
def state(n,t):
    A=shift(n)
    A[0,-1]=0
    A=(A+A.T)/2
    x,V=np.linalg.eigh(A)
    check(x,path(n)[::-1])
    _,_,p=stats(x,t)
    return (V*p)@V.T
for n in range(2,27):
    f=phases(n)
    for r in [.01,.25,.5,.8,.95,.999]:
        score,p,t=gibbs(np.cos(f),r)
        check([np.dot(np.roll(p,j),np.exp(1j*f)) for j in range(n)],r*np.exp(1j*f))
        assert score>=-1e-12
print("150 discrete phase scans attain the Gibbs bound at every setting.")
for n in range(2,18):
    for t in [.05,1.,4.,17.]:
        rho=state(n,t)
        mix=np.kron(np.eye(2)*.5,rho)
        r=stats(path(n),t)[0]
        v=shift(2*n)
        obs=[]
        for a in phases(2*n+1):
            u=drive(n,a)
            U=np.tile(u,2)
            measured=np.trace(mix@(U.conj()[:,None]*v*U[None,:]))
            check(measured,r*np.exp(1j*a))
            obs.append(np.trace(rho@(u.conj()[:,None]*shift(n)*u[None,:])))
        check(np.mean(np.array(obs)*np.exp(-1j*phases(2*n+1))),r)
print("64 two-copy constructions reproduce the full circle and the one-copy Fourier score.")
# Block test including gaps and degeneracy. Check closed walk powers separately.
for _ in range(250):
    d=int(rng.integers(2,23))
    g=rng.integers(0,d,size=d)
    m=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    m=m/np.linalg.norm(m,2)
    T=(g[:,None]-g[None,:]==1)*m
    w=np.linalg.eigvalsh((T+T.conj().T)/2)
    for power in range(1,19):
        assert (w**power).sum()<=(path(d)**power).sum()+1e-9
    for t in [.1,1,3]:
        assert np.exp(t*w).sum()<=np.exp(t*path(d)).sum()+1e-9
print("4,500 graded trace moment tests and 750 partition comparisons passed.")
for d in range(1,10):
    for _ in range(5):
        g=rng.integers(-3,6,size=d)
        for m in [2,4,6,8]:
            for word in product((1,-1),repeat=m):
                if sum(word)!=0:continue
                steps=np.cumsum((0,)+word)
                width=int(np.ptp(steps))
                counts={j:np.count_nonzero(g==j) for j in set(g)}
                assert sum(min(counts.get(j+x,0) for x in steps) for j in counts)<=max(d-width,0)
print("Exact walk counting bounds passed for random integer grade tables.")
for r in [.5,.75,.9,.95,.99]:
    cost=lambda v:gibbs(v,r)[0]/np.log(2)
    C=cost(np.cos(phases(2048)))
    print("visibility %5.2f, minimum circle size %2d, bits for 2, 4, 8, continuous, path 64:"%(r,math.ceil(pi/math.acos(r))),
        ' '.join('%.7f'%x for x in [cost(np.cos(phases(n))) for n in (2,4,8)]+[C,cost(path(64))]))
    assert C<cost(path(64)) and abs(C-cost(path(20000)))<.002
# Tight observer-specific cost. Leave state zero vacant, or partially refill it.
def binary(x):
    return -sum(y*math.log(y) for y in (x,1-x) if y>0)
cases=0
for n in range(3,20):
    v=shift(n)
    for fraction in [.1,.5,.9,.999]:
        target=fraction*np.cos(pi/n)
        J,_,t=gibbs(path(n-1),target)
        sigma=state(n-1,t)
        for fill in [0.,1e-6,.001,.1]:
            rho=np.zeros((n,n))
            rho[0,0]=fill
            rho[1:,1:]=(1-fill)*sigma
            score=loop=0.
            for angle in phases(n+1):
                u=drive(n,angle)
                obs=u.conj()[:,None]*v*u[None,:]
                z=np.exp(1j*angle)
                check(np.trace(rho@obs),z*(1-fill)*target)
                c=np.trace(rho@obs@v.T)
                check(c,z*((1-fill)+fill*np.exp(-1j*n*angle)))
                score+=(np.trace(rho@obs)/z).real/(n+1)
                loop+=(c/z).real/(n+1)
            check(loop,1-fill)
            check(score,(1-fill)*target)
            eig=np.linalg.eigvalsh(rho)
            positive=eig>0
            N=np.log(n)+np.sum(eig[positive]*np.log(eig[positive]))
            check(N,np.log(n)-binary(fill)-(1-fill)*(np.log(n-1)-J))
            e=2*fill-fill*fill
            reduced=max(0.,score-np.sqrt(e))
            bound=np.log(n/(n-1))-binary(e)+(1-e)*gibbs(path(n-1),reduced)[0]
            assert bound<N+1e-9
            if fill==0:check(N,bound)
            cases+=1
    # N=n samples miss the wrap term, N=n+1 resolves it.
    check(np.mean(np.exp(-1j*n*phases(n))),1.)
    check(np.mean(np.exp(-1j*n*phases(n+1))),0.)
print(cases,"joint observer and loop tests, including 68 exact entropy optima.")
for d in [7,8,16,32,64]:
    exact=(np.log(d/(d-1))+gibbs(path(d-1),.9)[0])/np.log(2)
    print("r=0.90, d=%2d, minimum joint cost %.8f bits, trace loss %.8f"%(d,exact,2/d))
