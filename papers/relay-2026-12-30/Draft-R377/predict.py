"""Tests for adjacent labels and predicting the next one. NumPy."""
from fractions import Fraction as F
import numpy as np
from numpy.linalg import solve,norm,eigvalsh
assert __debug__
def tr(x):return np.trace(x).real
def vec(x):return x.reshape(-1)
def sup(d,fn):return np.column_stack([vec(fn(e.reshape(d,d))) for e in np.eye(d*d)])
rng=np.random.default_rng(6983)
def rand(d):
    return (rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))/np.sqrt(2*d)
def state(d):
    r=rand(d)
    x=r@r.conj().T+.08*np.eye(d)
    return x/tr(x)
def root(x):
    d,v=np.linalg.eigh(x)
    assert min(d)>-1e-11
    return (v*np.sqrt(np.maximum(d,0)))@v.conj().T

def classify(d,n,common):
    p=rng.uniform(.02,1,d)
    p=p/p.sum()
    rho=np.diag(p)
    I=np.eye(d)
    # sigma_i is the unnormalized stationary state immediately after label i.
    q=rng.uniform(.1,1,n)
    q=q/q.sum()
    hidden=[state(d) for _ in q]
    if common:hidden=[hidden[0]]*n
    sigma=[s*w for s,w in zip(hidden,q)]
    sig=sum(sigma)
    ks=[2*s/np.add.outer(p,p) for s in sigma]
    k=sum(ks)
    assert all(min(eigvalsh(ki))>0 for ki in ks)
    assert norm(k@rho-rho@k)>1e-9
    # Each element measures k_i then prepares sigma_i/tr(sigma_i).
    h=np.diag(rng.uniform(-3,3,d))
    rate=rng.uniform(.01,.9)
    def D(z):return 1j*(h@z-z@h)+rate*(I*np.trace(rho@z)-z)
    R=sup(d,lambda z:(z@k+k@z)/2-D(z))
    E=[solve(R,vec(ki)).reshape(d,d) for ki in ks]
    assert norm(sum(E)-I)<1e-10 and all(min(eigvalsh(e))>-1e-10 for e in E)
    joint=np.array([[tr(s@e) for e in E] for s in sigma])
    assert norm(joint.sum(0)-q)+norm(joint.sum(1)-q)<1e-9
    C=joint-np.outer(q,q)
    sym=(C+C.T)/2
    M=C.T@np.diag(1/q)@C
    assert min(eigvalsh(sym-M))>-1e-10
    T=joint/q[:,None]
    assert np.linalg.svd((2*T-np.eye(n))*np.sqrt(q[:,None]/q[None,:]),
                         compute_uv=False)[0]<1+1e-9
    # Refine the last label by decomposing each conditional state.
    history=[]
    for s in sigma:
        U=np.linalg.qr(rand(d))[0]
        for v in (root(s)@U).T:history.append(np.outer(v,v.conj()))
    assert norm(sum(history)-sig)<1e-10
    risk=np.zeros_like(sym)
    info=0
    for z in history:
        w=tr(z)
        r=np.array([tr(z@e)/w for e in E])
        info+=w*(r@np.log(r/q))
        risk+=w*np.outer(r-q,r-q)
        B=2*z/np.add.outer(p,p)
        assert min(eigvalsh(B))>-1e-10
        for a,e in zip(q,E):
            Y=e-a*I
            val=tr(z@Y)**2/w
            assert val<=min(tr(rho@Y@B@Y),tr(z@Y@Y))+1e-9
    assert info<=np.log(sum(np.diag(joint)/q))+1e-9
    assert min(eigvalsh(sym-risk))>-1e-9
    assert min(eigvalsh(risk-M))>-1e-9
    for e,a in zip(E,q):
        Y=e-a*I
        G=D(Y@Y)-Y@D(Y)-D(Y)@Y
        assert min(eigvalsh(G))>-1e-9
        RY=(k@Y+Y@k)/2-D(Y)
        assert abs(2*tr(rho@Y@RY)-tr(rho@Y@k@Y)-tr(sig@Y@Y)-tr(rho@G))<1e-9
    if common:assert abs(tr(sym))+norm(risk)<1e-9
    return tr(sym),tr(M),tr(risk),norm(C-C.T)

def exact():
    for g in [F(0),F(1,100),F(1,3),F(1),F(4)]:
        s=1/(1+g)
        joint=[[F(1,2)*(s*(i==j)+(1-s)/2) for j in range(2)] for i in range(2)]
        delta=sum(joint[i][i] for i in range(2))-F(1,2)
        gain=sum((2*joint[i][j]-F(1,2))**2 for i in range(2) for j in range(2))/2
        assert gain==delta*s
        print('Reset rate',g,'excess',delta,'gain',gain,'ratio',gain/delta)
    bits=(1,1,0,0)
    pairs=[(bits[i-1],bits[i]) for i in range(4)]
    assert len(set(pairs))==4 and sum(a==b for a,b in pairs)==2
    split=sum(abs(int(bits[i]==j)-int(bits[i-1]==j))
              for i in range(4) for j in range(2))*F(1,8)
    assert split==F(1,2)
    print('Four-cycle. Excess 0, two-sign gain 1/2, label imbalance',split)
    q=[F(i,10) for i in range(1,5)]
    assert sum(q)==1 and sum(x*x for x in q)==F(3,10)

if __name__=='__main__':
    exact()
    vals=[classify(d,n,False) for d in [2,3,5] for n in [2,3,5] for _ in range(30)]
    for _ in range(30):
        classify(4,4,True)
    print('270 general and 30 proportional-intensity noncommuting examples passed.')
    means=np.mean(np.array(vals),axis=0)
    print('Seeded means: excess, last-label gain, refined gain, asymmetry norm')
    print(*[format(x,'.8f') for x in means])
    assert means[-1]>.00001
