"""R327. Bell tests, virtual projection histories and sharp delayed alternatives."""
import numpy as np
from math import log,sqrt
rng=np.random.default_rng(327)
eye=np.eye(2)
flip=eye[::-1]
def mass_log(x):
    return x*log(x) if x>0 else 0.
def cost(q,e,n):
    if (n-1)*q<=e:return 0.
    return mass_log(q)+mass_log(e)-mass_log(q+e)+q*log(n)+e*log(n/(n-1))
def assess(W,p,n):
    D=len(p)
    # Identity target. Visible index first. A Bell overlap leaves a hidden amplitude.
    A=lambda B: np.trace(B.reshape(2,D,2,D),axis1=0,axis2=2)/2
    def prob(B):return float(np.sum(abs(B)**2*p[None,:]))
    L=A(W)
    prod=np.eye(2*D)
    K=np.eye(D)
    f=[]; first=[]; mixed=[]
    for t in range(n):
        prod=W@prod
        f.append(max(0.,1-prob(A(prod))))
        after=L@K
        first.append(max(0.,prob(K)-prob(after)))
        mixed.append((np.linalg.norm(K)**2-np.linalg.norm(after)**2)/D)
        K=after
        ef=sum(f[:-1])
        assert sum(first[:-1])<=4*ef+1e-10
        assert sqrt(f[-1])<=sqrt(first[-1])+sqrt(ef)+1e-6
    d=log(D)+sum(mass_log(x) for x in p)
    assert max(np.diff(mixed))<1e-10
    e=sum(f[:-1])
    lower=cost(max(0.,sqrt(f[-1])-sqrt(e))**2,4*e,n)
    assert d+1e-9>=cost(first[-1],sum(first[:-1]),n)>=lower-1e-9
    if min(p)>0:
        assert f[-1]<=(1+(n-1)*sqrt(max(p)/min(p)))**2*f[0]+1e-8
    return f,d,lower
def model(n,h,r,q):
    D=r+(n-1)*h
    w=np.zeros((2*D,2*D))
    p=np.zeros(D)
    for i in range(D):
        active=i<h*n
        j=(i//n)*n+(i+1)%n if active else i
        w[j::D,i::D]=flip if active and i%n==n-1 else eye
        if active and i%n==0:p[i]=q/h
        if not active:p[i]=(1-q)/(r-h)
    assert abs(sum(p)-1)<1e-10 and np.allclose(w.T@w,np.eye(2*D))
    return w,p
print("n  D  launch rank  first failure  entropy deficit  guaranteed nats")
for n,h,r,q in [(2,1,1,1),(3,2,3,6/7),(6,1,3,.75),(8,2,2,1),(10,1,4,.6)]:
    w,p=model(n,h,r,q)
    f,d,low=assess(w,p,n)
    assert max(f[:-1])<1e-12 and abs(f[-1]-q)<1e-12
    assert d>=q*log(n)-1e-10
    assert np.dot(p,p)*len(p)>=(1+q*(sqrt(n)-1))**2-1e-10
    if q==n*h/len(p):assert abs(d-q*log(n))<1e-10
    print(n,len(p),r,"%.8f %.8f %.8f"%(f[-1],d,low))
w,p=model(6,1,3,.75)
for mix in (0.,1e-6,.001,.05,1.):
    x=(1-mix)*p+mix/len(p)
    f,d,lower=assess(w,x,6)
    print("uniform admixture %.6f, early sum %.8f, sixth %.8f, deficit %.8f, floor %.8f"%
          (mix,sum(f[:-1]),f[-1],d,lower))
count=0
for D in range(1,9):
    for _ in range(25):
        g=rng.normal(size=(2*D,2*D))+1j*rng.normal(size=(2*D,2*D))
        H=g+g.conj().T
        e,V=np.linalg.eigh(H)
        for a in (.001,.1,1):
            w=(V*np.exp(1j*a*e))@V.conj().T
            for p in (np.ones(D)/D,rng.dirichlet(np.ones(D)),np.eye(D)[0]):
                assess(w,p,7)
                count+=1
print(count,"unitary and launch checks, seven ticks each")
for angle in (.1,.01,.001):
    W=np.array([[np.cos(angle),-np.sin(angle)],[np.sin(angle),np.cos(angle)]])
    f,_,_=assess(W,np.ones(1),6)
    print("fully mixed launch, angle %.3g, sixth/first %.8f, bound 36"%(angle,f[-1]/f[0]))
