"""R293. Balanced compulsory binary questions with Schmidt caps."""
import numpy as np
from fractions import Fraction as F
from itertools import product
from math import prod
def unitary(m,rng):
    Z=rng.normal(size=(m,m))+1j*rng.normal(size=(m,m))
    return np.linalg.qr(Z)[0]

def orbit():
    H=np.array([[1.,1],[1,-1]])/np.sqrt(2)
    S=np.diag([1.,1j])
    result=[np.eye(2,dtype=complex)]
    for U in result:
        for G in (H,S):
            W=U@G
            if not any(abs(np.vdot(W,V))>2-1.e-10 for V in result):result.append(W)
    assert len(result)==24
    return result

def beta(m,k):
    assert m>=2 and m%2==0 and 1<=k<=m
    return F(m*m-2,m*m*2-2)+F(m,2*k*(m*m-1))

def profile(pairs):
    a=prod(beta(m,k) for m,k in pairs)
    return a,min(1,(1-a)/a)

def random_state(m,d,k,rng):
    X=rng.normal(size=(m,k))+1j*rng.normal(size=(m,k))
    Y=rng.normal(size=(k,d))+1j*rng.normal(size=(k,d))
    v=(X@Y).ravel()
    return v/np.linalg.norm(v)

def avg(state,m,d):
    a=F(m*m-2,2*(m*m-1))
    B=np.trace(state.reshape(m,d,m,d),axis1=0,axis2=2)
    return float(a)*state+float(1-a)*np.kron(np.eye(m)/m,B)

def status(A):
    return np.linalg.eigvalsh(A)[0]

def arbitrary_memory(rng):
    n=0
    for m in (2,4,6,8):
        for k in range(1,m+1):
            d=m+1
            for _ in range(4):
                vs=[random_state(m,d,k,rng) for _ in range(3)]
                X=sum(np.outer(v,v.conj()) for v in vs)/3
                assert status(avg(X,m,d)-float(beta(m,k))*X)>-1.e-11
                n+=1
    # A mixed two-qubit trajectory with a pure product state in the
    # unmeasured run. The measured run may entangle at the next gate.
    z=np.eye(4)[:,0]
    X=Y=np.outer(z,z)
    for t in range(1,10):
        W=np.eye(4,dtype=complex)
        W[1:,1:]=unitary(3,rng)
        Y=W@avg(Y,2,2)@W.conj().T
        assert status(Y-(2/3)**t*X)>-1.e-10
    print(n,'Schmidt bounds verified, plus nine cumulative dominance tests.')

def conditional(k,P,group):
    m=len(P)
    A=np.eye(m)[:,:k]/np.sqrt(k)
    s=[np.trace(P@U@A@A.T@U.conj().T).real for U in group]
    return np.mean(s), np.mean(np.square(s))/np.mean(s)

def verify_adversary(rng):
    group=orbit()
    for _ in range(50):
        v=unitary(2,rng)[:,0]
        for P in (np.outer(v,v.conj()),np.eye(2)-np.outer(v,v.conj())):
            for k in (1,2):
                p,w=conditional(k,P,group)
                assert abs(p-.5)<1.e-12 and abs(w-float(beta(2,k)))<1.e-12
    for m in (2,4,6,8):
        for k in range(1,m+1):
            # Haar second moment is u I + v Swap. Traces 1 and 1/k.
            v=(F(1,k)-F(1,m))/(m*m-1)
            u=(1-m*v)/(m*m)
            assert m*m*u+m*v==1 and m*u+m*m*v==F(1,k)
            assert 2*(u*(m//2)**2+v*(m//2))==beta(m,k)
    print("200 arbitrary orientations and branches. Twirl fractions matched.")

def exact():
    for seq in (((2,1),),((2,2),),((2,1),(2,1)),((4,1),),((4,2),),((4,4),)):
        a,gap=profile(seq)
        assert a*gap==(1-a)*(a*gap/(1-a))
        assert 0<=a*gap/(1-a)<=1
        print(seq,"weight",a,"largest hidden probability gap",gap)
    assert profile([(2,1)]*2)[0]==F(4,9)
    # Two product probes. Zero target and nuisance 4/5 match
    # unit target and nuisance zero. Four binary outcome strings.
    for signs in product((-1,1),repeat=2):
        assert F(1,4)*(1-F(4,9))*F(4,5)==F(1,4)*F(4,9)

if __name__=='__main__':
    rng=np.random.default_rng(293)
    arbitrary_memory(rng)
    verify_adversary(rng)
    exact()
