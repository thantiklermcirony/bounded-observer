"""Finite clocks through arbitrary channels. Python 3.12, NumPy. Run with assertions."""
import numpy as np
from math import sqrt, pi
assert __debug__
rng=np.random.default_rng(102)
def adj(A):return A.conj().T
def tn(A):return np.linalg.svd(A,compute_uv=False).sum()
def near(x,y):assert np.allclose(x,y,atol=2e-10,rtol=2e-10),(x,y)
def fourier(d):
    return np.exp(2j*pi*np.outer(np.arange(d),np.arange(d))/d)/sqrt(d)
def chirp(d):
    return np.roll(np.eye(d),1,axis=0)@np.diag(np.exp(1j*pi*np.arange(d)**2/d))
def test(K,w):
    d=len(w)
    near(sum(adj(A)@A for A in K),np.eye(d))
    c=np.sqrt(w[1:]*w[:-1])
    M=sum((A[:,1:]*c)@adj(A[:,:-1]) for A in K)
    a,s,b=np.linalg.svd(M)
    U=a@b
    score=s.sum()
    # Actual discrete uniform input phases and the optimal readout's first moment.
    z=2*pi*np.arange(d+1)/(d+1)
    initial=np.sqrt(w[:,None])*np.exp(-1j*np.outer(np.arange(d),z))
    table=sum(np.sum((U@A@initial).conj()*(A@initial),axis=0) for A in K)
    near(np.mean((np.exp(1j*z)*table).real),score)
    err=sum((abs(U@A[:,:-1]-A[:,1:])**2).sum(axis=0) for A in K)
    near(err@c,2*(c.sum()-score))
    # Column Gram matrices of the left and right strips with a coherent index.
    X,Y=(np.column_stack([A[:,r:r+d-1]*np.sqrt(c/c.sum()) for A in K]) for r in (0,1))
    G,H=adj(X)@X,adj(Y)@Y
    near(tn(Y@adj(X)),score/c.sum())
    D=tn(G-H)/2
    assert 1-D-1e-9<=score/c.sum()<=sqrt(max(0,1-D**2))+1e-9
    return score,U,err
def decoder(K,w,P):
    d=len(w)
    score,U,a=test(K,w)
    near(P,P@P);near(P,adj(P))
    Q=np.eye(len(P))-P
    c=np.sqrt(w[1:]*w[:-1])
    V=np.stack(K)
    p=sum((abs(P@A)**2).sum(0) for A in K)
    e=np.maximum(np.r_[1-p[0],p[1:]],0)
    r=V
    out=[]
    for j in range(d):
        out.append(P@r)
        r=adj(U)@Q@r
    out.append(r)
    actual=np.stack(out)
    ideal=np.zeros_like(actual)
    for j in range(d):ideal[j,:,:,j]=V[:,:,0]
    near(np.sum(abs(actual)**2,axis=(0,1,2)),np.ones(d))
    diff=(actual-ideal).reshape(-1,d)
    B=np.cumsum(np.sqrt(2*e))+np.r_[0,np.cumsum(np.sqrt(a))]
    assert np.all(np.linalg.norm(diff,axis=0)<=B+1e-8)
    assert np.linalg.norm(diff,2)<=np.linalg.norm(B)+1e-8
    Delta=a@c/2
    coarse=np.sqrt(2*np.arange(1,d+1)*np.cumsum(e))+np.sqrt(2*Delta*np.r_[0,np.cumsum(1/c)])
    assert np.linalg.norm(diff,2)<=np.linalg.norm(coarse)+1e-6
    return np.linalg.norm(diff,2),np.linalg.norm(coarse)
def counts(d):
    # All complex Toeplitz matrices, filtered through second timing basis.
    W=chirp(d)
    B=[np.eye(d,k=k) for k in range(1-d,d)]
    pairs=[adj(W)@A@W for A in B]
    rank=np.linalg.matrix_rank(np.stack([(M[1:,1:]-M[:-1,:-1]).ravel() for M in pairs]),tol=1e-9)
    return 2*d-1-rank
w=np.array([884,3094,4760,4250,2380,833,168,15])/16384
near(w.sum(),1)
d=len(w)
base=test([np.eye(d)],w)[0]
F=fourier(d)
Z=np.eye(d)
timing=[np.outer(f,f.conj()) for f in F]
energy=[np.outer(f,f) for f in Z]
near(test(timing,w)[0],base)
near(test(energy,w)[0],0)
near(test([np.eye(d)/sqrt(2),np.diag((-1.)**np.arange(d))/sqrt(2)],w)[0],0)
print('Mean cosine: ideal %.10f, destructive Fourier %.10f, recorded energy 0.'%(base,test(timing,w)[0]))
print('Fourier channel after coded reordering %.10f.'%test([A@chirp(d) for A in timing],w)[0])
for n in range(5,18):assert counts(n)==1
print('Two timing settings leave a one-dimensional intersection for d = 5 through 17.')
for n in range(2,11):
    for _ in range(12):
        z=rng.normal(size=(3*n,n))+1j*rng.normal(size=(3*n,n))
        K=list(np.linalg.qr(z)[0].reshape(3,n,n))
        p=rng.uniform(.1,1,n);p/=sum(p)
        decoder(K,p,np.diag([1]+[0]*(n-1)))
print('108 random channels passed the discrete score, shift, fidelity bounds and decoder checks.')
P=np.diag([1]+[0]*(d-1))
for p in (0.,1e-8,1e-5):
    K=[sqrt(1-p)*Z,sqrt(p)*np.roll(Z,1,axis=0)]
    err,bnd=decoder(K,w,P)
    print('Cyclic shift probability %.1e, decoder isometry error %.9f, bound %.9f.'%(p,err,bnd))
    if p==0:near(err,0)
# Reference endpoint matters. A central mark misses an extreme coherence.
for d0 in (3,5,8):
    I=np.eye(d0)
    C=np.outer(I[0],I[-1])+np.outer(I[-1],I[0])
    K=[]
    for s in (-1,1):
        v,R=np.linalg.eigh((I+s*C)/2)
        K.append(np.kron(I[:2,:2][:,len(K):len(K)+1],(R*np.sqrt(np.maximum(v,0)))@R.T))
    near(test(K,np.ones(d0)/d0)[0],1-1/d0)
    near(sum(adj(A)@np.kron(np.eye(2),np.diag(I[1]))@A for A in K),np.diag(I[1]))
    assert abs((adj(K[0])@K[0])[0,-1])>.49
print('Interior-mark counterexamples verified for 3, 5 and 8 levels.')
def diag_channel(prob):
    blocks=[]
    for i,row in enumerate(prob):
        A=np.zeros((prob.size,prob.shape[1]),complex)
        A[i*d:(i+1)*d]=np.diag(np.sqrt(row))
        blocks.append(A)
    return blocks
m=np.arange(2,10)
k=sqrt(65/3)
E=np.hypot(m,k)
mu=m/E
t=pi/(2*E[0])
c=np.sqrt(w[1:]*w[:-1])
def report(title,f):
    prob=np.array([f,1-f])
    S=test(diag_channel(prob),w)[0]
    near(S,sum(c*np.sqrt(prob[:,1:]*prob[:,:-1]).sum(0)))
    binary=(1+sum(np.sqrt(prob[:,0]*prob[:,-1])))/2
    print('%s: cosine %.10f, binary success %.10f.'%(title,S,binary))
    return S,binary
f=(k*np.sin(t*E)/E)**2
near(report('R101 fixed spin',f)[1],(1+sqrt(12/77))/2)
near(report('Positive energy, real ports',(1-mu)/2)[1],(1+sqrt(39/44))/2)
near(report('Positive energy, quadrature',np.ones(d)/2),[base,1])
for j in range(d):
    x=sqrt((1+mu[j])/2)
    for sig in (-1,1):
        u=np.array([x,sig*sqrt((1-mu[j])/2)])
        near(np.array([[m[j],sig*k],[sig*k,-m[j]]])@u,E[j]*u)
qin=4*(w@(E**2)-(w@E)**2)
cov=w@(E*mu)-(w@E)*(w@mu)
def fisher(L,R):
    a=(abs(L)**2+abs(R)**2)/2
    b=(L.conj()*R).real
    prob=a[:,None]+b[:,None]*mu
    p=prob@w
    J=sum(b**2/p)
    assert J<=1/(1-(w@mu)**2)+1e-10
    qout=4*(w@(E**2)-sum((prob@(E*w))**2/p))
    near(qin-qout,4*J*cov**2)
    return qout
qout=fisher(*fourier(2))
print('Moving time QFI %.10f before, %.10f after real ports.'%(qin,qout))
for n in range(2,10):
    for _ in range(10):
        U=np.linalg.qr(rng.normal(size=(n,2))+1j*rng.normal(size=(n,2)))[0]
        fisher(*U.T)
print('80 spin-independent analyzers passed the local information identity.')
# Tight classical tradeoff. The same permanent record must answer either question.
def classical(p):
    rows=np.vstack([F*np.sqrt(p),F*np.sqrt(1-p)])
    near(adj(rows)@rows,np.eye(d))
    near((abs(rows[:d])**2).sum(axis=0),p)
    # Best guess for each record is the phase of its first harmonic.
    cos=sum(abs((rows[:,1:]*rows[:,:-1].conj())@c))
    upper=sum(c*(np.sqrt(p[1:]*p[:-1])+np.sqrt((1-p[1:])*(1-p[:-1]))))
    near(cos,upper)
    return cos
for eps in (0,.01,.05,.1,.5):
    p=np.r_[1-eps,np.full(d-1,eps)]
    upper=base-c[0]*(1-2*sqrt(eps*(1-eps)))
    near(classical(p),upper)
    for _ in range(200):
        p=rng.uniform(0,eps,d)
        p[0]=1-p[0]
        assert classical(p)<=upper+1e-10
    print('Max per-level error %.2f: attained classical ceiling %.10f.'%(eps,upper))
# A witness beyond a binary classical exclusion using the entangled input bound.
for delta in [1e-5,1e-4]:
    eps=delta
    B=np.sqrt(2*eps)*np.arange(1,d+1)+np.sqrt(2*delta*np.r_[0,np.cumsum(1/c)])
    Fmin=max(0,1-(B@B)/(2*d))**2
    print('Both deficits <= %.0e: entanglement fidelity >= %.7f, dimension >= %d.'%(eps,Fmin,np.ceil(d*Fmin)))
# Prospective fixed acceptance rule. No measurements used.
n=5000
alpha=.025
pad=sqrt(2*np.log(1/alpha)/n)
cap=base-c[0]*(1-2*sqrt(.01*.99))
false_alarm=alpha+8*.99**600
assert .875-pad>cap and false_alarm<.05
print('Proposed 9800-trial screen: lower cosine at threshold %.9f, false alarm <= %.8f.'%(.875-pad,false_alarm))
