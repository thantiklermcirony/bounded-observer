"""Finite two-tick common-clock test. No tag supplied to the Bell decoder."""
import numpy as np
from ports import coin,unitary,links_to_gate,walk

def phase_metric(A,B):
    return np.sqrt(max(0.,1-abs(np.vdot(A,B)/len(A))**2))

def power(A,j):
    return np.linalg.matrix_power(A,j)

def launch(a,b):
    s=np.sqrt(1-a*a)
    u=np.sqrt(1-b*b)
    z=np.array([1/(a*u),1.,0.,-1/(s*b)])
    Z=z@z
    return (np.kron(coin(a),coin(b))@(z/np.sqrt(Z)))[:,None],Z

def frames(c1,c2,d1,d2,A,B,F,G,J,V,T=2):
    d=d1*d2
    post,Z=launch(c1,c2)
    # Basis order direction1, label1, direction2, label2.
    z=np.kron(post,np.eye(d)).reshape(2,2,d1,d2,d).transpose(0,2,1,3,4).reshape(4*d,d)
    X=links_to_gate(c1,d1,lambda t,x,r:(A,B)[r])
    Y=links_to_gate(c2,d2,lambda t,x,r:(F,G)[r])
    H=walk(X,Y,d1,d2,-1,1,T,launch=z)
    tags={key:power(V,T-key[0])@J@w for key,w in H.items()}
    if T==2:
        C=np.kron(A,G)
        seq=[V@J@C,J@C@np.kron(A,F),J@C@np.kron(B,G)]
        assert set(tags)=={(1,0,0),(2,1,0),(2,-1,0)}
        for k,m in zip(((1,0,0),(2,1,0),(2,-1,0)),seq):
            assert abs(np.sqrt(Z)*tags[k]-m).max()<1.e-12
    return tags

def score(tags,U):
    d=len(U)
    H=sum(np.vdot(x,x).real/d for x in tags.values())
    return H,sum(abs(np.trace(U.conj().T@x)/d)**2 for x in tags.values())/H

def stats(mats):
    H=list(mats.values())
    d=len(H[0])
    M=np.stack([x.ravel() for x in H],axis=1)
    M/=np.linalg.norm(M)
    cap=np.linalg.eigvalsh(M.conj().T@M)[-1]
    R=M*np.sqrt(3*d)
    v=[R[:,i].reshape(d,d) for i in range(3)]
    Q=sum(phase_metric(U,V)**2 for i,U in enumerate(v) for V in v[:i])
    assert Q<=9*(1-cap)+1.e-11
    return cap

if __name__=='__main__':
    rng=np.random.default_rng(265)
    a=b=1/np.sqrt(2)
    for d1,d2 in ((1,2),(2,2),(3,2)):
        d=d1*d2
        J=unitary(rng,d)
        A=unitary(rng,d1)
        G=unitary(rng,d2)
        C=np.kron(A,G)
        V=J@C@J.conj().T
        full=(A,np.exp(.88j)*A,np.exp(.475j)*G,G,J,V)
        for T in (2,3,5,8):
            tags=frames(a,b,d1,d2,*full,T)
            H,f=score(tags,J@power(C,T))
            if T==2:
                assert abs(H-1/3)<1.e-12
                assert abs(stats(tags)-1)<1.e-12
            assert abs(f-1)<1.e-12
        print("Labels",d1,d2,"joint write basis mixed, hides all tag coordinates, exact to tick 8.")
        bad=(*full[:-1],np.eye(d))
        t=frames(a,b,d1,d2,*bad)
        print("Storage stopped. Bell ceiling %.8f"%stats(t))
        assert stats(t)<.999999
        for _ in range(5):
            B,F=unitary(rng,d1),unitary(rng,d2)
            W=unitary(rng,d)
            tags=frames(a,b,d1,d2,A,B,F,G,J,W)
            eta=1-stats(tags)
            assert phase_metric(A,B)**2<=9*eta+1e-11
            assert phase_metric(G,F)**2<=9*eta+1e-11
            assert phase_metric(W,V)**2<=13.5*eta+1e-11
    # Access to label 1 only, label 2 is trivial. Compare a weak per-tick drift.
    print("Flight increment   frozen tag Bell optimum   matched tag")
    for h in (0.,.01,.08,.5,np.pi):
        A=np.diag([1.,np.exp(1j*h)])
        t=frames(a,b,2,1,A,A,np.eye(1),np.eye(1),np.eye(2),np.eye(2))
        f=.5+.5*abs((1+2*np.exp(1j*h))/3)
        assert abs(stats(t)-f)<1.e-12
        print("%10.6f           %.9f         1."%(h,f))
    print("All tests use the same brightness and the same three first-contact probabilities.")
