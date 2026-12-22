"""Check the full source states, projectors, readout, interactions and blind spots."""
import numpy as np
from math import sqrt,pi
from levels import regular,compact,separated,sparse,labels,groups,counts,period,meter
def chk(a,b):
    assert np.max(np.abs(a-b))<2e-9
def ensemble(a):
    n=len(a)
    energy=np.add.outer(a,a).ravel()
    V=np.exp(-2j*pi*np.outer(np.arange(n),np.arange(n))/n)
    states=[]
    for d in range(n):
        u=np.tile(V[:,d],n)/n
        states.append(np.outer(u,u.conj())*(energy[:,None]==energy))
    return np.stack(states)
def projectors(a):
    n=len(a);out={}
    for s,S in groups(a).items():
        H=period(n,S)
        h=len(H)
        for b in sorted(S):
            c=sorted((b+t)%n for t in H)
            if c[0]!=b:continue
            for r in range(h):
                w=np.zeros(n*n,complex)
                for j in c:
                    w[(s-j)%n*n+j]=np.exp(-2j*pi*j*r/n)/sqrt(h)
                out.setdefault((h,r),np.zeros((n*n,n*n),complex))
                out[h,r]+=np.outer(w,w.conj())
    chk(sum(out.values()),np.eye(n*n))
    return out
def trial(a):
    # A pointer has n states. For class h and remainder r, map the
    # n/h most populated inputs to all outputs equal to r modulo h.
    n=len(a)
    states=ensemble(a)
    Ps=projectors(a)
    for (h,r),P in Ps.items():
        chk(P@P,P)
        chk(P@states,states@P)
        for d,D in enumerate(states):
            if d%h!=r:chk(P@D,0)
    W=np.zeros((n*n*n,)*2,complex)
    for (h,r),P in Ps.items():
        k=n//h
        perm=np.array([h*(i%k)+(i//k+r)%h for i in range(n)])
        U=np.eye(n)[:,perm]
        W+=np.kron(P,U)
    chk(W.conj().T@W,np.eye(n**3))
    hst,one,safe=counts(a)
    checks=[]
    for slots in (1,2,4,8):
        R=n//slots
        m=np.diag([1/R]*R+[0]*(n-R))
        score=0
        for d,D in enumerate(states):
            joint=W@np.kron(D,m)@W.conj().T
            reduced=np.trace(joint.reshape(n*n,n,n*n,n),axis1=1,axis2=3)
            chk(reduced,D)
            score+=np.trace(joint[d::n,d::n]).real/n
        chk(score,float(meter(n,hst,slots)))
        checks.append(score)
    # Independent readers copying the preserved classes remain correlated.
    for d,D in enumerate(states):
        K=[P@D@P for P in Ps.values()]
        chk(sum(K),D)
        for j,X in enumerate(K):
            for k,P in enumerate(Ps.values()):
                chk(np.trace(P@X),np.trace(X) if j==k else 0)
    print('ordered labels',a,'  simulated',*[round(s,7) for s in checks])
def pinched(n,a):
    # Compare all common-start states projected to each AP signature.
    E=np.add.outer(np.arange(n),np.arange(n))
    T=np.arange(n)
    patterns=[]
    for x in range(n):
        for y in range(n):patterns.append(E[(x-T)%n,(y+T)%n]==x+y)
    B=np.array(patterns)
    mask=np.all(B[:,None,:]==B[None,:,:],axis=2)
    return ensemble(a)*mask
def validate():
    n=8
    for p in (regular,sparse,compact,separated):
        a=labels(p)
        trial(a)
        chk(pinched(n,a),pinched(n,list(range(n))))
    print('Full 512-dimensional readouts preserved all eight conditional states.')
    print('All four spectra give the same states after AP signature projection.')
    # Nonselective dephasing by a one-shot optimal PVM.
    a=list(range(n))
    states=ensemble(a)
    U=np.exp(-2j*pi*np.outer(a,a)/n)/sqrt(n)
    measurements=[]
    for d in range(n):
        basis=np.array([np.kron(U[:,i],U[:,(i+d)%n]) for i in range(n)])
        measurements.append(basis.T@basis.conj())
    chk(sum(measurements),np.eye(n*n))
    q=sum(np.trace(P@D).real for P,D in zip(measurements,states))/n
    post=sum(P@states[0]@P for P in measurements)
    err=np.linalg.eigvalsh(post-states[0])
    leak=0
    def same(x,y):
        b,c=divmod(x,n); e,f=divmod(y,n)
        S=lambda j,k:{t for t in range(n) if (j-t)%n+(k+t)%n==j+k}
        return S(b,c)==S(e,f)
    for x in range(n*n):
        for y in range(n*n):
            if not same(x,y):leak+=sum(abs(P[y,x])**2 for P in measurements)/(n*n)
    assert q<= (sqrt(15/64)+sqrt(leak))**2
    print('unrestricted PVM on regular input: score %.6f, trace distance %.6f, leakage %.6f'%(
        q,np.sum(abs(err))/2,leak))
if __name__=='__main__':validate()
