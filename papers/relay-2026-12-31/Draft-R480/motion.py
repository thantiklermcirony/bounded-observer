"""R480 independent motion checks. No external data. Float64 diagnostics."""
from pathlib import Path
import importlib.util
import turn
import numpy as np
from scipy.linalg import schur
from functools import reduce
def k(*a):return reduce(np.kron,a)
I=np.eye(2);X=I[::-1];Z=np.diag([1.,-1.]);Y=1j*X@Z
P=[I,X,Y,Z]
v=np.array([2.,1,1,1,1])/np.sqrt(8)
R=k(2*np.outer(v,v)-np.eye(5),np.eye(8))
V=k(v[:,None],I,I[:,0:1],I)
Zz=k(np.eye(10),Z,I)
def step(m,a=1,b=1):
 D=np.diag([1,1,1,-1])
 chi=k(X,I,I);H=k(X,X,I)
 S=np.zeros((40,40))
 for i,d in enumerate((chi,-a*H,-b*H,-chi,(-2*chi+np.sqrt(5)*k(Z,D))/3)):
  S[i*8:i*8+8,i*8:i*8+8]=d
 return k(np.eye(20),m)@(np.eye(40)-1j*R)@(np.eye(40)+1j*S)/2

def earlier():
    for d in ("Draft-R478","R478-shared"):
        p=Path(__file__).resolve().parent.parent/d/"direct.py"
        if p.exists():
            spec=importlib.util.spec_from_file_location("direct478",p)
            x=importlib.util.module_from_spec(spec)
            spec.loader.exec_module(x)
            return x
    raise FileNotFoundError("R478 companion required")

e0,e1=I
u=(e0+e1)/np.sqrt(2);w=(e0-e1)/np.sqrt(2)
spins=[u,w,(u-1j*np.sqrt(5)*w)/np.sqrt(6)]
sources=[u,w,(e0+1j*e1)/np.sqrt(2),(e0-1j*e1)/np.sqrt(2),e0,e1]
bell=(k(e0,e0)+k(e1,e1))/np.sqrt(2)
M=np.array([[3.,-4.],[4.,3.]])/5

def direct():
    full=earlier()
    # Order: route, spin x2, vertex, signs x2, source.
    W=k(np.eye(160),M)@(k(full.physical(1),np.diag([1,0]))+k(full.physical(-1),np.diag([0,1])))
    launches=[(s,q) for s in spins for q in sources[::2]]
    big=np.stack([k(v,s,e0,e0,bell,q) for s,q in launches],axis=1)
    A=step(M)
    small=np.stack([k(v,s,e0,q) for s,q in launches],axis=1)
    parity=k(np.ones(40),np.array([1,-1,-1,1]),np.ones(2))
    for t in range(513):
        p=parity@(np.abs(big)**2)
        r=np.sum(small.conj()*(Zz@small),axis=0).real
        assert np.max(abs(p-r))<2e-11
        big=W@big;small=A@small
    print("320 vs 40 components, parity matched for nine launches, ticks 0 to 512")

def parts(M):
    U=step(M)
    T,L=schur(U,output="complex")
    z=T.diagonal()
    assert np.max(abs(U@L-L*z))<1e-11
    active=np.linalg.norm(L.conj().T@V,axis=1)>1e-8
    assert active.sum()==20
    L=L[:,active];z=z[active]
    return z,L.conj().T@V,L.conj().T@Zz@L

def diagnostic(m,n):
    z,J,Q=parts(np.array([[m,-n],[n,m]])/np.hypot(m,n))
    q=np.array(turn.classifier(m,n),float)
    for i,s in enumerate(spins):
        for source in sources:
            r=np.array([np.vdot(source,o@source).real for o in P])
            a=J@k(s,source)
            assert abs(np.diag(Q).real@abs(a)**2-q[i]@r)<1e-10
    print("All 18 initial spin/source combinations match exact coefficients at",m,n)
    return q

def sign_trial(z,J,Q,rng,idx,base,n=45000):
    v=J@k(spins[0],sources[idx])
    t=rng.integers(base,base+100000,size=n)
    a=(z[:,None]**t)*v[:,None]
    signal=(a.conj()*(Q@a)).sum(axis=0).real
    assert np.max(abs(signal))<=1+1e-9
    return int(np.where(2*rng.random(n)-1<signal,1,-1).sum())

def mean(z,J,Q,s,q,base,size):
    y=z.conj()[:,None]*z[None,:]
    np.fill_diagonal(y,0)
    avg=y**base*(1-y**size)/(size*(1-y))
    np.fill_diagonal(avg,1)
    a=J@k(s,q)
    return np.vdot(a,(Q*avg)@a).real

def examples(c):
    z,J,Q=parts(M)
    rng=np.random.default_rng(480)
    for i in [2,3]:
        total=sign_trial(z,J,Q,rng,i,13063)
        assert (total>45000*c[0,0])==(i==2)
        print("Hidden ticks sampled; source Y",1 if i==2 else -1,"sum",total,"of 45000")
    inv=np.linalg.inv(c[:,1:])
    trials=300000000
    for r in [[0,0,0],[.48,-.64,.6],[0,1,0],[.1,.2,-.7]]:
        val,vec=np.linalg.eigh(sum(x*A for x,A in zip([1]+r,P))/2)
        assert min(val)>-1e-10
        mu=np.array([sum(p*mean(z,J,Q,s,q,1009,10**7) for p,q in zip(val,vec.T)) for s in spins])
        assert np.max(abs(mu-c@np.array([1]+r)))<471/10**7
        signs=2*rng.binomial(trials,(1+mu)/2)/trials-1
        rec=inv@(signs-c[:,0])
        assert max(abs(rec-r))<.1
        print("Aggregated binomial draws",r,"estimated",*(format(x,'.4f') for x in rec))

if __name__=='__main__':
    direct()
    c=diagnostic(3,4)
    diagnostic(0,1)
    examples(c)
